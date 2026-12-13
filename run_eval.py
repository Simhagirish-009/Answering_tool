"""Run the ten test questions against sample_study_doc.pdf and write results.md / results.json.

Each answerable question lists the page(s) that actually contain the answer and keywords the
answer must contain. Each unanswerable question must produce the NOT_FOUND message.
"""
import json
import sys

from pdf_qa import NOT_FOUND, PDFQA

PDF = sys.argv[1] if len(sys.argv) > 1 else "sample_study_doc.pdf"

# (question, pages that hold the answer, keywords required in the answer; None pages => must abstain)
TESTS = [
    ("What is the overall chemical equation for photosynthesis?", {1}, ["6co2", "6h2o", "c6h12o6", "6o2"]),
    ("Where in the chloroplast do the light-dependent reactions take place, and what do they produce?", {2}, ["thylakoid", "atp", "nadph", "oxygen"]),
    ("What is photolysis and what does it release?", {2}, ["split", "water", "oxygen"]),
    ("Which enzyme fixes carbon dioxide in the Calvin cycle, and what does it attach CO2 to?", {3}, ["rubisco", "rubp"]),
    ("How many turns of the Calvin cycle are needed to make one glucose molecule?", {3}, ["six turns"]),
    ("What happens to photosynthesis above about 40 degrees Celsius?", {4}, ["denature"]),
    ("How do CAM plants reduce water loss?", {5}, ["night", "stomata"]),
    ("Does the oxygen released in photosynthesis come from water or from carbon dioxide?", {2, 6}, ["water"]),
    ("Who discovered the Calvin cycle and in what year?", None, None),
    ("How many chloroplasts are in a typical spinach leaf cell?", None, None),
]


def main():
    qa = PDFQA(PDF)
    rows, md = [], []
    for n, (q, pages, kws) in enumerate(TESTS, 1):
        r = qa.ask(q)
        retrieved_pages = [h["page"] for h in r["retrieved"]]
        if pages is None:  # must abstain
            expected = "abstain"
            checks = {"abstained": r["answer"] == NOT_FOUND}
        else:
            expected = f"answer on p.{'/'.join(map(str, sorted(pages)))}"
            checks = {
                "retrieval_hit": bool(pages & set(retrieved_pages)),
                "cited_page_correct": bool(pages & set(r["pages"])),
                "answer_has_keywords": all(k in r["answer"].lower() for k in kws),
            }
        ok = all(checks.values())
        rows.append({"n": n, "question": q, "expected": expected, "checks": checks, "pass": ok, **{
            k: r[k] for k in ("answer", "pages", "coverage_topk", "coverage_best", "answerable")},
            "retrieved": [{k: h[k] for k in ("rank", "page", "score", "text")} for h in r["retrieved"]]})

    passed = sum(r["pass"] for r in rows)
    md.append("# Test results: ten questions on `sample_study_doc.pdf`\n")
    md.append(f"**{passed}/{len(rows)} passed.** Abstention rule: top-3 passages must cover at least "
              f"{qa.min_coverage:.0%} of the question's idf-weighted terms and the best passage at least "
              f"{qa.min_best_coverage:.0%}.\n")
    md.append("| # | Question | Expected | Decision | Cited pages | Coverage (top-3 / best) | Pass |")
    md.append("|---|---|---|---|---|---|---|")
    for r in rows:
        md.append(f"| {r['n']} | {r['question']} | {r['expected']} | "
                  f"{'answered' if r['answerable'] else 'abstained'} | "
                  f"{', '.join(map(str, r['pages'])) or '-'} | {r['coverage_topk']} / {r['coverage_best']} | "
                  f"{'PASS' if r['pass'] else 'FAIL'} |")
    md.append("")
    for r in rows:
        md.append(f"## Q{r['n']}. {r['question']}\n")
        md.append(f"*Expected:* {r['expected']}  \n*Checks:* " +
                  ", ".join(f"{k}={'yes' if v else 'NO'}" for k, v in r["checks"].items()) + "\n")
        md.append("**Retrieval results (top 3 passages)**\n")
        for h in r["retrieved"]:
            snippet = h["text"] if len(h["text"]) < 260 else h["text"][:257] + "..."
            md.append(f"{h['rank']}. page {h['page']}, BM25 {h['score']}: {snippet}")
        md.append("")
        md.append(f"**Answer:** {r['answer']}  ")
        md.append(f"**Source pages:** {', '.join(map(str, r['pages'])) or 'none'}\n")
    open("results.md", "w").write("\n".join(md))
    json.dump(rows, open("results.json", "w"), indent=2)
    print(f"{passed}/{len(rows)} passed")
    for r in rows:
        print(f"Q{r['n']:>2} {'PASS' if r['pass'] else 'FAIL'}  cov={r['coverage_topk']}/{r['coverage_best']}  "
              f"pages={r['pages']}  {r['checks']}")


if __name__ == "__main__":
    main()
