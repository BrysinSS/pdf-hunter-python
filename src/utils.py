# src/utils.py

from typing import Optional, Any, List


def clean_doi(doi: Optional[str]) -> Optional[str]:
    if doi is None:
        return None
    doi = doi.strip().lower()
    if doi.startswith("https://doi.org/"):
        doi = doi.replace("https://doi.org/", "")
    if doi.startswith("http://doi.org/"):
        doi = doi.replace("http://doi.org/", "")
    return doi if doi else None


def is_valid_url(url: Optional[str]) -> bool:
    if not url or not isinstance(url, str):
        return False
    return url.startswith("http://") or url.startswith("https://")


def safe_get(json_obj: Any, path: List[str]) -> Optional[Any]:
    current = json_obj
    for key in path:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def extract_pdf_from_candidates(candidates: List[str]) -> Optional[str]:
    for url in candidates:
        if isinstance(url, str) and url.lower().endswith(".pdf"):
            return url
    return None
