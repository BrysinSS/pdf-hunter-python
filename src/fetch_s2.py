# src/fetch_s2.py

import requests
from typing import Optional, List

from models import Article, FetchResult


def build_s2_url(article: Article) -> Optional[str]:
    if not article.doi:
        return None

    doi = article.doi
    return (
        f"https://api.semanticscholar.org/graph/v1/paper/"
        f"DOI:{doi}?fields=url,title,openAccessPdf"
    )


def fetch_s2_pdf(article: Article) -> FetchResult:
    api_url = build_s2_url(article)
    if not api_url:
        return FetchResult(pdf=None, candidates=[], source="S2")

    pdf_url: Optional[str] = None
    candidates: List[str] = []

    try:
        response = requests.get(api_url, timeout=8)
        if response.status_code == 200:
            data = response.json()
            open_pdf = data.get("openAccessPdf")
            if isinstance(open_pdf, dict):
                pdf_url = open_pdf.get("url")
                if pdf_url:
                    candidates.append(pdf_url)
    except Exception:
        pass

    return FetchResult(
        pdf=pdf_url,
        candidates=candidates,
        source="S2"
    )
