# src/pdf_hunter.py

import json
import pandas as pd
from typing import List, Dict

from models import Article
from merge_logic import merge_all

from fetch_arxiv import fetch_arxiv_pdf
from fetch_hal import fetch_hal_pdf
from fetch_zenodo import fetch_zenodo_pdf
from fetch_s2 import fetch_s2_pdf
from fetch_unpaywall import fetch_unpaywall_pdf


def load_articles(path: str) -> List[Article]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Support format: [{ "articles": [ ... ] }]
    if (
        isinstance(data, list)
        and len(data) == 1
        and isinstance(data[0], dict)
        and "articles" in data[0]
    ):
        data = data[0]["articles"]

    articles: List[Article] = []
    for item in data:
        articles.append(
            Article(
                title=item.get("title"),
                doi=item.get("doi"),
                url=item.get("url"),
                canonical_doi=item.get("canonical_doi"),
            )
        )
    return articles


def process_articles(articles: List[Article]) -> List[Dict]:
    fetchers = [
        fetch_arxiv_pdf,
        fetch_hal_pdf,
        fetch_zenodo_pdf,       # ← Added Zenodo source
        fetch_s2_pdf,
        fetch_unpaywall_pdf
    ]

    results: List[Dict] = []

    for article in articles:
        best = merge_all(article, fetchers)

        results.append(
            {
                "title": article.title,
                "doi": article.doi,
                "pdf_url": best.pdf,
                "source": best.source,
                "status": best.status,
            }
        )

    return results


def save_results(path: str, rows: List[Dict]) -> None:
    df = pd.DataFrame(rows)
    df.to_csv(path, index=False, encoding="utf-8")


if __name__ == "__main__":
    articles = load_articles("input/articles.json")
    results = process_articles(articles)
    save_results("output/articles_pdf_results.csv", results)

