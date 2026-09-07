# PDF Hunter

Resolve open-access publication PDF links from structured article metadata using explicit source priority and official APIs/document endpoints, without scraping.

## Problem

Publication metadata and PDF availability are distributed across repositories. PDF Hunter applies a visible selection rule to multiple sources and records both resolved and unresolved articles in CSV.

## What it does

Reads article JSON, queries each applicable source, chooses the first available PDF according to a fixed priority, and writes `title,doi,pdf_url,source,status`.

## Architecture

```mermaid
flowchart LR
  I[Article JSON] --> L[Load Article records]
  L --> F[Query five source adapters]
  F --> P[Apply explicit priority]
  P --> O[CSV with URL and status]
```

## Sources and priority

| Priority | Source | Implemented access | Input used |
|---|---|---|---|
| 1 | arXiv | HEAD request to an official PDF endpoint | arXiv ID extracted from URL or DOI |
| 2 | HAL | HEAD request to an official document endpoint | HAL/TEL ID extracted from URL or DOI |
| 3 | Zenodo | Records API; first matching record, first PDF file | DOI |
| 4 | Semantic Scholar (`S2`) | Graph API, `openAccessPdf` | DOI |
| 5 | Unpaywall | DOI API, `best_oa_location.url_for_pdf` | DOI and contact email |

See [adapters](src) and [priority implementation](src/merge_logic.py). arXiv and HAL use document checks, not metadata API queries. The tool locates links; it does not download PDF contents.

## Engineering decisions

Selection is deterministic **for fixed source responses**. Live upstream records and availability can change; identical input alone does not guarantee identical results. All adapters are called sequentially, even when a higher-priority source succeeds. Dataclasses separate article input, per-source results and final selection.

## Quick start

Use Python 3.11 or 3.12. Dependency versions are not pinned in this repository.

```bash
git clone https://github.com/BrysinSS/pdf-hunter-python.git
cd pdf-hunter-python
python -m venv .venv
```

Activate with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell, or `source .venv/bin/activate` in bash. Then:

```bash
python -m pip install -r requirements.txt
python -c "import pandas, requests"
```

Set `UNPAYWALL_EMAIL` to your own contact email if using Unpaywall. Without it, that adapter is skipped. Other adapters still run. Set environment variables in the current shell; do not commit contact configuration.

Run from the repository root:

```bash
python src/pdf_hunter.py
```

The script reads [input/articles.json](input/articles.json) and overwrites [output/articles_pdf_results.csv](output/articles_pdf_results.csv). Keep the existing `output/` directory. A full run makes live requests for every article and may take several minutes.

## Real input and recorded output

This excerpt keeps only the four fields consumed by the loader from the first checked-in article:

```json
[{
  "title": "Notes on the projective limit theorem of Kolmogorov",
  "doi": "10.1007/978-3-0348-0382-3_23",
  "url": "https://doi.org/10.1007/978-3-0348-0382-3_23",
  "canonical_doi": "10.1007/978-3-0348-0382-3_23"
}]
```

Its matching row in the committed CSV:

```csv
title,doi,pdf_url,source,status
Notes on the projective limit theorem of Kolmogorov,10.1007/978-3-0348-0382-3_23,,none,not found
```

This is a recorded result, not a claim about current availability. The loader also accepts the n8n export wrapper `[{"articles": [...]}]`. [Literature Parser](https://github.com/BrysinSS/literature-parser-n8n) produces compatible records, but DOI formatting needs attention below.

## Failure behavior

- Missing identifiers skip the relevant lookup.
- Requests use adapter-specific timeouts of 5–10 seconds.
- Non-success responses and caught exceptions yield an empty candidate.
- With no selected candidate: empty `pdf_url`, `source=none`, `status=not found`.
- Network errors, throttling and actual absence are not distinguished in output.
- Invalid input JSON or file-write errors can stop the process.

There is no retry/backoff policy, persistent response cache or detailed error log.

## Testing, limitations and status

Runnable API/document resolver with committed input and output. No automated test suite or GitHub Actions workflow is included.

DOIs are used as provided; the loader does not strip `https://doi.org/`, and `canonical_doi` is not used for lookup. Use bare DOI strings for DOI-based APIs. arXiv/HAL ID parsing covers limited formats. The code checks selected endpoint responses, not PDF content or reuse rights. Upstream access requirements and limits must be checked before a live batch.

Offline loading and result-selection checks can establish local behavior, but they cannot establish current provider availability. This project is not presented as production-ready.

## License

No LICENSE file is included. No open-source license is inferred.
