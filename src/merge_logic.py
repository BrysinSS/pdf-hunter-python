# src/merge_logic.py

from typing import List, Callable

from models import Article, FetchResult, BestResult

# Новый приоритет, с учётом Zenodo
PRIORITY = ["arXiv", "HAL", "Zenodo", "S2", "Unpaywall"]


def choose_best_result(results: List[FetchResult]) -> BestResult:
    for source in PRIORITY:
        for result in results:
            if result.source == source and result.pdf:
                return BestResult(
                    pdf=result.pdf,
                    source=result.source,
                    status="ok"
                )

    return BestResult(
        pdf=None,
        source="none",
        status="not found"
    )


def merge_all(article: Article, fetchers: List[Callable[[Article], FetchResult]]) -> BestResult:
    results: List[FetchResult] = []

    for fetcher in fetchers:
        try:
            result = fetcher(article)
            results.append(result)
        except Exception:
            results.append(
                FetchResult(pdf=None, candidates=[], source=fetcher.__name__)
            )

    return choose_best_result(results)

