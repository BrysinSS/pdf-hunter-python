# src/fetch_unpaywall.py

import requests
from typing import Optional, List

from models import Article, FetchResult


EMAIL = "pdf.hunter.bot@example.com"


def build_unpaywall_url(article: Article) -> Optional[str]:
    if not article.doi:
        return None
    return f"https://api.unpaywall.org/v2/{article.doi}?email={EMAIL}"


def fetch_unpaywall_pdf(article: Article) -> FetchResult:
    api_url = build_unpaywall_url(article)
    if not api_url:
        return FetchResult(pdf=None, candidates=[], source="Unpaywall")

    pdf_url: Optional[str] = None
    candidates: List[str] = []

    try:
        response = requests.get(api_url, timeout=8)
        if response.status_code == 200:
            data = response.json()
            loc = data.get("best_oa_location")
            if isinstance(loc, dict):
                pdf_url = loc.get("url_for_pdf")
                if pdf_url:
                    candidates.append(pdf_url)
    except Exception:
        pass

    return FetchResult(
        pdf=pdf_url,
        candidates=candidates,
        source="Unpaywall"
    )
