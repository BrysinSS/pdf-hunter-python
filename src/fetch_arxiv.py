# src/fetch_arxiv.py

import re
import requests
from typing import Optional

from models import Article, FetchResult


def extract_arxiv_id(article: Article) -> Optional[str]:
    if article.url:
        # https://arxiv.org/abs/1234.56789
        m = re.search(r"arxiv\.org/abs/([0-9]+\.[0-9]+)", article.url)
        if m:
            return m.group(1)

        # https://arxiv.org/pdf/1234.56789.pdf
        m = re.search(r"arxiv\.org/pdf/([0-9]+\.[0-9]+)\.pdf", article.url)
        if m:
            return m.group(1)

    if article.doi and "arxiv" in article.doi.lower():
        # DOI вида 10.48550/arXiv.2101.00001
        m = re.search(r"arxiv\.([0-9]+\.[0-9]+)", article.doi.lower())
        if m:
            return m.group(1)

    return None


def fetch_arxiv_pdf(article: Article) -> FetchResult:
    arxiv_id = extract_arxiv_id(article)
    if not arxiv_id:
        return FetchResult(pdf=None, candidates=[], source="arXiv")

    pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"

    try:
        response = requests.head(pdf_url, timeout=5)
        if response.status_code == 200:
            pdf = pdf_url
        else:
            pdf = None
    except Exception:
        pdf = None

    return FetchResult(
        pdf=pdf,
        candidates=[pdf_url],
        source="arXiv"
    )
