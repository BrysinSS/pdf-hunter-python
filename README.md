# PDF-Hunter (Python)

PDF-Hunter is a deterministic Python tool for locating open-access PDF versions
of scientific publications based on structured metadata.

The tool queries multiple official open-access sources and selects the best
available PDF using explicit priority rules.

---

## Function
- Input: structured article metadata (JSON)
- Output: CSV file with resolved PDF links
- Only official public APIs
- No scraping
- No heuristic guessing

---

## Sources
- arXiv
- HAL (hal.archives-ouvertes.fr)
- Semantic Scholar
- Unpaywall

---

## Project Structure
pdf_hunter_python/
├── src/
├── input/
├── output/
├── README.md
└── requirements.txt

---

## Requirements
Python 3.10+

Dependencies:
- requests
- pandas

---

## Usage
1. Put articles.json into the input/ directory
2. Run:
   python src/pdf_hunter.py
3. Results are written to:
   output/articles_pdf_results.csv

---

## Status
Working prototype.

---

## Author
Stanislav Brysin
