# src/fetch_hal.py

import re
import requests
from typing import Optional

from models import Article, FetchResult


def extract_hal_id(article: Article) -> Optional[str]:
    # Check URL
    if article.url:
        m = re.search(r"(hal|tel)-[0-9]{8}", article.url.lower())
        if m:
            return m.group(0)

    # Check DOI
    if article.doi:
        m = re.search(r"(hal|tel)-[0-9]{8}", article.doi.lower())
        if m:
            return m.group(0)

    return None


def fetch_hal_pdf(article: Article) -> FetchResult:
    hal_id = extract_hal_id(article)
    if not hal_id:
        return FetchResult(pdf=None, candidates=[], source="HAL")

    # HAL direct PDF endpoint
    pdf_url = f"https://hal.archives-ouvertes.fr/{hal_id}/document"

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
        source="HAL"
    )
