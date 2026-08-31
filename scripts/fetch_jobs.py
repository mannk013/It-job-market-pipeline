"""
fetch_jobs.py

Pobiera oferty pracy z publicznego API Arbeitnow (bez klucza API)
i zapisuje surowe dane do pliku JSON w data/raw/.

Dokumentacja: https://www.arbeitnow.com/blog/job-board-api

Uwaga historyczna: pierwotnie ten skrypt korzystał z API Remotive, ale
darmowa wersja tamtego API ogranicza wyniki do małej, stałej próbki
(niezależnie od filtra kategorii) — najwyraźniej w ramach przejścia
na płatny model "Remotive Accelerator". Arbeitnow pozostaje w pełni
darmowe i wspiera paginację, więc lepiej nadaje się do tego projektu.
"""

import requests
import json
import time
from datetime import datetime
from pathlib import Path

BASE_URL = "https://www.arbeitnow.com/api/job-board-api"

# Ile stron pobrać (każda strona to zwykle ok. 100 ofert)
MAX_PAGES = 10

RAW_DATA_DIR = Path(__file__).parent.parent / "data" / "raw"


def fetch_page(page: int) -> list[dict]:
    """Pobiera jedną stronę wyników z API Arbeitnow."""
    params = {"page": page}
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data.get("data", [])


def main():
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    all_jobs = []
    for page in range(1, MAX_PAGES + 1):
        print(f"Pobieranie strony {page}...")
        jobs = fetch_page(page)
        if not jobs:
            print("  Brak więcej wyników, kończę.")
            break
        print(f"  Pobrano {len(jobs)} ofert")
        all_jobs.extend(jobs)
        time.sleep(1)  # uprzejmość wobec API — nie bombardujemy serwera

    # Usuwamy ewentualne duplikaty po polu 'slug' (unikalny identyfikator oferty)
    unique_jobs = {job["slug"]: job for job in all_jobs}.values()
    unique_jobs = list(unique_jobs)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = RAW_DATA_DIR / f"jobs_{timestamp}.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(unique_jobs, f, ensure_ascii=False, indent=2)

    print(f"\nZapisano {len(unique_jobs)} unikalnych ofert do: {output_path}")


if __name__ == "__main__":
    main()