from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Article:
    title: str
    doi: Optional[str]
    url: Optional[str]
    canonical_doi: Optional[str]


@dataclass
class FetchResult:
    pdf: Optional[str]
    candidates: List[str]
    source: str  # "arXV" | "HAL" | "S2" | "Unpaywall"


@dataclass
class BestResult:
    pdf: Optional[str]
    source: str  # same as above
    status: str  # "ok" | "not found"
