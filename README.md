# PDF Question Answering

Ask questions about a single text-based PDF. The tool retrieves the most relevant passages, builds an answer from them, and shows the PDF page numbers it used. When the document does not contain enough evidence, it replies **"I could not find this in the document"** instead of guessing.

## Files

| File | Purpose |
|---|---|
| `pdf_qa.py` | The tool: loads the PDF, retrieves passages, answers, cites pages |
| `sample_study_doc.pdf` | 6-page sample study guide on photosynthesis |
| `make_sample_pdf.py` | Regenerates the sample PDF |
| `run_eval.py` | Runs the ten test questions and writes the results report |
| `results.md` / `results.json` | Test results: retrieved passages, answers, cited pages |

## Setup

Python 3.9 or newer.

```bash
pip install pypdf pdfplumber reportlab
```

- `pypdf` is the only package required to ask questions.
- `pdfplumber` is used as a fallback if `pypdf` extracts no text.
- `reportlab` is only needed by `make_sample_pdf.py`.

## Ask a question

```bash
python pdf_qa.py sample_study_doc.pdf "What enzyme fixes carbon dioxide in the Calvin cycle?"
```

Output shows the answer with `[p.N]` page tags, the list of source pages, and the top 3 retrieved passages with their scores.

Other modes:

```bash
python pdf_qa.py sample_study_doc.pdf -i            # interactive; empty line quits
python pdf_qa.py sample_study_doc.pdf "..." --json  # machine-readable output
```

## Use your own PDF

Pass its path instead of `sample_study_doc.pdf`. The PDF must be text-based: if you can select and copy text in a PDF viewer, it works. Scanned PDFs raise an error and need OCR first. Page numbers in answers are PDF page indexes starting at 1, which may differ from numbers printed on the pages.

## Use from Python

```python
from pdf_qa import PDFQA

qa = PDFQA("sample_study_doc.pdf")
result = qa.ask("How many turns of the Calvin cycle are needed per glucose?")

print(result["answer"])      # answer text with [p.N] tags, or the not-found message
print(result["pages"])       # cited pages, e.g. [3]
print(result["retrieved"])   # top passages: rank, page, score, text
print(result["answerable"])  # False if the tool abstained
```

## How it works

1. **Load**: extract text page by page and remove repeated headers and footers.
2. **Index**: split pages into sentences, group them into overlapping 3-sentence passages that remember their page, and build a BM25 index.
3. **Retrieve**: rank passages for the question and keep the top 3.
4. **Check evidence**: the top 3 passages must cover at least 60% of the question's weighted terms, and the best single passage at least 40%. Words that appear nowhere in the document count heavily against coverage. If the check fails, the tool answers "I could not find this in the document".
5. **Answer**: pick the sentences from the retrieved passages that best cover the question, each tagged with its page.

Answers are extractive: sentences copied from the document, not newly written prose.

## Run the test questions

```bash
python run_eval.py
```

This runs ten questions against the sample PDF (eight answerable, two not in the document), prints pass/fail per question, and rewrites `results.md` and `results.json`. The questions are hard-coded in the `TESTS` list in `run_eval.py`; edit it to test a different document.

Current result: 9 of 10 pass. A separate set of 7 fresh questions scored 5 of 7. All misses were false abstentions (see Limitations).

## Optional: answers written by Claude

This path has not been tested.

```bash
pip install anthropic
export ANTHROPIC_API_KEY=your_key
python pdf_qa.py sample_study_doc.pdf "..." --llm
```

Only the retrieved passages are sent to Claude, with instructions to answer from them or reply that it could not find the answer. The evidence check in step 4 still runs first. The model defaults to `claude-sonnet-5-5`; override it with the `QA_MODEL` environment variable.

## Tuning

Settings are constructor arguments to `PDFQA(...)`:

| Argument | Default | Effect |
|---|---|---|
| `min_coverage` | 0.60 | Lower it to answer more questions; wrong answers to out-of-document questions become more likely |
| `min_best_coverage` | 0.40 | Same trade-off, applied to the single best passage |
| `top_k` | 3 | Number of passages retrieved |
| `window`, `stride` | 3, 2 | Passage size and overlap, in sentences |

## Limitations

- **Vocabulary mismatch causes false abstentions.** Retrieval matches words, not meaning. "How do CAM plants reduce water loss?" abstains because the document says "save water", and generic words like "role" or "examples" that are absent from the document can also trigger abstention. Embeddings or LLM query expansion would help.
- **Extra sentences.** Answers sometimes include a loosely related extra sentence. Check the cited pages.
- **Small evaluation.** The ten test questions were used while fixing bugs, so 9 of 10 is a development score. The 5 of 7 on fresh questions is the better estimate of real accuracy.
- **Single document, text only.** No OCR, and tables or figures are not understood.
