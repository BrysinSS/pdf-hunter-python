# src/fetch_zenodo.py

import requests
from typing import Optional, List

from models import Article, FetchResult


def build_zenodo_url(article: Article) -> Optional[str]:
    if not article.doi:
        return None

    doi = article.doi
    return f"https://zenodo.org/api/records?q=doi:{doi}"


def fetch_zenodo_pdf(article: Article) -> FetchResult:
    api_url = build_zenodo_url(article)
    if not api_url:
        return FetchResult(pdf=None, candidates=[], source="Zenodo")

    pdf_url: Optional[str] = None
    candidates: List[str] = []

    try:
        response = requests.get(api_url, timeout=10)
        if response.status_code != 200:
            return FetchResult(pdf=None, candidates=[], source="Zenodo")

        data = response.json()

        # Zenodo API returns hits in "hits": {"hits": [...]}
        hits = data.get("hits", {}).get("hits", [])
        if not hits:
            return FetchResult(pdf=None, candidates=[], source="Zenodo")

        entry = hits[0]

        # Extract files list (if exists)
        files = entry.get("files", [])
        for file_entry in files:
            fname = file_entry.get("key", "")
            if fname.lower().endswith(".pdf"):
                pdf_url = file_entry.get("links", {}).get("self")
                if pdf_url:
                    candidates.append(pdf_url)
                    break

    except Exception:
        pass

    return FetchResult(
        pdf=pdf_url,
        candidates=candidates,
        source="Zenodo"
    )
