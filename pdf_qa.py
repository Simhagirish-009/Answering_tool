"""Question answering over a single text-based PDF, with page citations.

Pipeline
  1. Load   - extract text page by page (pypdf, falling back to pdfplumber);
              drop running headers/footers that repeat across pages.
  2. Index  - split each page into sentences, group them into overlapping
              3-sentence passages that remember their page number, build BM25.
  3. Retrieve - rank passages for the question.
  4. Gate   - if the retrieved text does not cover the question's important
              terms, answer NOT_FOUND instead of guessing.
  5. Answer - default: extractive (picks the sentences from the retrieved
              passages that best cover the question). Optional: --llm sends
              only the retrieved passages to Claude.
  6. Cite   - every answer lists the PDF page numbers (1-based) it came from.

Usage
  python pdf_qa.py doc.pdf "What does RuBisCO do?"
  python pdf_qa.py doc.pdf -i                 # interactive prompt
  python pdf_qa.py doc.pdf "..." --json       # machine-readable output

Python
  from pdf_qa import PDFQA
  qa = PDFQA("doc.pdf"); result = qa.ask("...")
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import Counter

NOT_FOUND = "I could not find this in the document"

# --- text helpers -----------------------------------------------------------

STOPWORDS = set("""
a an the of to in on at for from by with without into onto over under about as is are was were be been being
am do does did doing done have has had having it its this that these those there here and or but if then so
than too very can could should would will shall may might must not no nor what which who whom whose when where
why how many much more most some any each every all both either neither one two per via also such only own same
other another i you he she we they me him her us them my your his our their come comes came get gets got make
makes made give gives given tell say says said explain describe name state
""".split())


def stem(tok: str) -> str:
    """Very light stemmer; only needs to be consistent between query and document."""
    if len(tok) > 4:
        for suf in ("ing", "ed", "es", "s"):
            if tok.endswith(suf) and len(tok) - len(suf) >= 3:
                tok = tok[: -len(suf)]
                break
    if len(tok) > 3 and tok.endswith("e"):  # take / takes -> tak, place / places -> plac
        tok = tok[:-1]
    return tok


def tokenize(text: str) -> list[str]:
    return [stem(t) for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS]


# split after . ! ? when followed by a capital letter, but not after list numbers like " 1."
_SENT_SPLIT = re.compile(r"(?<=[.!?])(?<!\b\d\.)\s+(?=[A-Z(])")


def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENT_SPLIT.split(text) if s.strip()]


# --- PDF loading ------------------------------------------------------------

def _extract_pages(pdf_path: str) -> list[str]:
    pages: list[str] = []
    try:
        from pypdf import PdfReader
        pages = [(p.extract_text() or "") for p in PdfReader(pdf_path).pages]
    except Exception:
        pages = []
    if not any(t.strip() for t in pages):
        try:
            import pdfplumber
            with pdfplumber.open(pdf_path) as pdf:
                pages = [(p.extract_text() or "") for p in pdf.pages]
        except Exception:
            pass
    return pages


def _strip_running_lines(pages: list[str]) -> list[str]:
    """Remove headers/footers: lines that (ignoring digits) repeat on >50% of pages."""
    if len(pages) < 3:
        return pages
    norm = lambda ln: re.sub(r"\d+", "#", ln.strip().lower())
    counts: Counter = Counter()
    for t in pages:
        counts.update({norm(ln) for ln in t.splitlines() if ln.strip()})
    cutoff = len(pages) / 2
    return ["\n".join(ln for ln in t.splitlines() if ln.strip() and counts[norm(ln)] <= cutoff)
            for t in pages]


def _end_headings(text: str) -> str:
    """Headings have no full stop, so they would glue onto the next sentence.
    Heuristic: a short line that starts with a capital/digit, has no closing punctuation and is
    followed by a line starting with a capital gets a full stop."""
    lines = text.splitlines()
    for i, ln in enumerate(lines[:-1]):
        s = ln.strip()
        if (s and len(s.split()) <= 8 and re.match(r"[A-Z0-9]", s) and not re.search(r"[.,;:!?]$", s)
                and re.match(r"\s*[A-Z]", lines[i + 1])):
            lines[i] = s + "."
    return "\n".join(lines)


def load_pdf(pdf_path: str) -> list[str]:
    pages = _extract_pages(pdf_path)
    if not pages or not any(t.strip() for t in pages):
        raise ValueError(
            "No extractable text found. This tool needs a text-based PDF; "
            "scanned PDFs need OCR first.")
    pages = _strip_running_lines(pages)
    return [re.sub(r"\s+", " ", _end_headings(t)).strip() for t in pages]


# --- index + retrieval ------------------------------------------------------

class PDFQA:
    def __init__(self, pdf_path: str, window: int = 3, stride: int = 2,
                 top_k: int = 3, min_coverage: float = 0.60, min_best_coverage: float = 0.40):
        self.pdf_path = pdf_path
        self.top_k = top_k
        self.min_coverage = min_coverage            # top-k passages together must cover this much query weight
        self.min_best_coverage = min_best_coverage  # ...and the single best passage this much
        self.pages = load_pdf(pdf_path)

        # passages: overlapping windows of sentences, each tied to one page
        self.passages: list[dict] = []
        for pno, text in enumerate(self.pages, start=1):
            sents = split_sentences(text)
            if not sents:
                continue
            starts = list(range(0, max(len(sents) - window, 0) + 1, stride))
            if starts[-1] + window < len(sents):
                starts.append(len(sents) - window)
            for s in starts:
                chunk = sents[s:s + window]
                self.passages.append({
                    "page": pno, "sent_start": s, "sentences": chunk,
                    "text": " ".join(chunk), "tokens": tokenize(" ".join(chunk)),
                })

        N = len(self.passages)
        df: Counter = Counter()
        for p in self.passages:
            df.update(set(p["tokens"]))
        self.N = N
        self.idf = {t: math.log(1 + (N - n + 0.5) / (n + 0.5)) for t, n in df.items()}
        self.idf_unseen = math.log(1 + (N + 0.5) / 0.5)  # a term absent from the whole document
        self.avgdl = sum(len(p["tokens"]) for p in self.passages) / max(N, 1)
        for p in self.passages:
            p["tf"] = Counter(p["tokens"])

    # BM25 ---------------------------------------------------------------
    def _bm25(self, q_terms: list[str], p: dict, k1: float = 1.5, b: float = 0.75) -> float:
        dl = len(p["tokens"])
        s = 0.0
        for t in q_terms:
            f = p["tf"].get(t, 0)
            if f:
                s += self.idf[t] * f * (k1 + 1) / (f + k1 * (1 - b + b * dl / self.avgdl))
        return s

    def _w(self, term: str) -> float:
        return self.idf.get(term, self.idf_unseen)

    def _coverage(self, q_terms: list[str], token_set: set[str]) -> float:
        total = sum(self._w(t) for t in q_terms)
        return sum(self._w(t) for t in q_terms if t in token_set) / total if total else 0.0

    def retrieve(self, question: str, k: int | None = None) -> list[dict]:
        q_terms = sorted(set(tokenize(question)))
        scored = [(self._bm25(q_terms, p), i) for i, p in enumerate(self.passages)]
        scored = [(s, i) for s, i in scored if s > 0]
        scored.sort(reverse=True)
        return [{**self.passages[i], "score": round(s, 3), "rank": r + 1}
                for r, (s, i) in enumerate(scored[: k or self.top_k])]

    # answering ----------------------------------------------------------
    def _extractive(self, q_terms: list[str], hits: list[dict]) -> tuple[str, list[int]]:
        """Greedy set cover: pick sentences that cover the most (idf-weighted) question terms."""
        cands = {}
        for h in hits:
            for j, s in enumerate(h["sentences"]):
                key = (h["page"], h["sent_start"] + j)
                if len(s.split()) < 7:  # headings / fragments are not answers
                    continue
                if key not in cands:
                    cands[key] = {"page": h["page"], "pos": key[1], "text": s,
                                  "toks": set(tokenize(s)), "rank": h["rank"]}
        total = sum(self._w(t) for t in q_terms) or 1.0
        remaining = set(q_terms)
        chosen = []
        while remaining and len(chosen) < 3:
            best, best_gain = None, 0.0
            for c in cands.values():
                if c in chosen:
                    continue
                gain = sum(self._w(t) for t in remaining if t in c["toks"])
                if gain > best_gain + 1e-9 or (abs(gain - best_gain) < 1e-9 and best and c["rank"] < best["rank"]):
                    best, best_gain = c, gain
            # first sentence only needs some gain; extra ones must add >= 20% of the question's weight
            if best is None or best_gain <= 0 or (chosen and best_gain / total < 0.20):
                break
            chosen.append(best)
            remaining -= best["toks"]
        # supporting sentences: coverage alone ignores sentences that repeat a term already covered
        # (e.g. the definition of a term vs. a sentence about it), so also add runners-up that match
        # the question nearly as well as the best sentence.
        overlap = lambda c: sum(self._w(t) for t in q_terms if t in c["toks"])
        if chosen:
            top = max(overlap(c) for c in cands.values())
            extras = sorted((c for c in cands.values() if c not in chosen),
                            key=lambda c: (-overlap(c), c["rank"]))
            for c in extras:
                if len(chosen) >= 3 or overlap(c) < 0.6 * top:
                    break
                chosen.append(c)
        chosen.sort(key=lambda c: (c["page"], c["pos"]))
        answer = " ".join(f"{c['text']} [p.{c['page']}]" for c in chosen)
        return answer, sorted({c["page"] for c in chosen})

    def _llm(self, question: str, hits: list[dict]) -> str:
        """Optional: answer with Claude using ONLY the retrieved passages."""
        import anthropic  # pip install anthropic; needs ANTHROPIC_API_KEY
        ctx = "\n\n".join(f"[p.{h['page']}] {h['text']}" for h in hits)
        prompt = (f"Answer the question using ONLY the passages below. Cite pages like [p.2]. "
                  f"If the passages do not contain the answer, reply exactly: {NOT_FOUND}\n\n"
                  f"Passages:\n{ctx}\n\nQuestion: {question}")
        msg = anthropic.Anthropic().messages.create(
            model=os.environ.get("QA_MODEL", "claude-sonnet-5-5"), max_tokens=400,
            messages=[{"role": "user", "content": prompt}])
        return msg.content[0].text.strip()

    def ask(self, question: str, use_llm: bool = False) -> dict:
        q_terms = sorted(set(tokenize(question)))
        hits = self.retrieve(question)
        result = {"question": question, "query_terms": q_terms, "retrieved": hits,
                  "coverage_topk": 0.0, "coverage_best": 0.0, "answerable": False,
                  "answer": NOT_FOUND, "pages": []}
        if not q_terms or not hits:
            return result
        result["coverage_topk"] = round(self._coverage(q_terms, set().union(*[set(h["tokens"]) for h in hits])), 3)
        result["coverage_best"] = round(self._coverage(q_terms, set(hits[0]["tokens"])), 3)
        if result["coverage_topk"] < self.min_coverage or result["coverage_best"] < self.min_best_coverage:
            return result  # insufficient evidence -> abstain
        result["answerable"] = True
        answer, pages = self._extractive(q_terms, hits)
        if use_llm:
            answer = self._llm(question, hits)
            pages = sorted({int(n) for n in re.findall(r"\[p\.(\d+)\]", answer)} or {h["page"] for h in hits})
        if not answer or NOT_FOUND.lower() in answer.lower():
            result["answerable"] = False
            return result
        result["answer"], result["pages"] = answer, pages
        return result


def format_result(r: dict) -> str:
    out = [f"Q: {r['question']}", ""]
    out.append(f"A: {r['answer']}")
    if r["pages"]:
        out.append(f"Source pages: {', '.join(map(str, r['pages']))}")
    out.append("")
    out.append(f"Retrieved (coverage top-k={r['coverage_topk']}, best={r['coverage_best']}):")
    for h in r["retrieved"]:
        out.append(f"  #{h['rank']} p.{h['page']} score={h['score']}  {h['text'][:110]}...")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("question", nargs="?")
    ap.add_argument("-i", "--interactive", action="store_true")
    ap.add_argument("--llm", action="store_true", help="generate with Claude from retrieved passages")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    qa = PDFQA(a.pdf)

    def run(q):
        r = qa.ask(q, use_llm=a.llm)
        print(json.dumps({k: v for k, v in r.items()}, indent=2, default=str) if a.json else format_result(r))

    if a.question:
        run(a.question)
    elif a.interactive:
        print(f"Loaded {len(qa.pages)} pages, {len(qa.passages)} passages. Empty line to quit.")
        while (q := input("\nQuestion> ").strip()):
            run(q)
    else:
        ap.error("give a question or use -i")
    return 0


if __name__ == "__main__":
    sys.exit(main())
