"""
fetch_jobs.py

Pobiera oferty pracy z publicznego API Remotive (bez klucza API)
i zapisuje surowe dane do pliku JSON w data/raw/.

Dokumentacja API: https://github.com/remotive-com/remote-jobs-api

Uwaga: Remotive prosi o nieodpytywanie API częściej niż 4x dziennie.
Ten skrypt jest przeznaczony do jednorazowego, dziennego uruchamiania
(np. przez cron albo ręcznie).
"""

import requests
import json
from datetime import datetime
from pathlib import Path

BASE_URL = "https://remotive.com/api/remote-jobs"

# Kategorie, które nas interesują (można rozszerzyć)
CATEGORIES = ["software-dev", "data"]

RAW_DATA_DIR = Path(__file__).parent.parent / "data" / "raw"


def fetch_jobs_for_category(category: str) -> list[dict]:
    """Pobiera listę ofert pracy dla danej kategorii z API Remotive."""
    params = {"category": category}
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    jobs = data.get("jobs", [])
    print(f"  Pobrano {len(jobs)} ofert dla kategorii '{category}'")
    return jobs


def main():
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    all_jobs = []
    for category in CATEGORIES:
        print(f"Pobieranie ofert: {category}...")
        jobs = fetch_jobs_for_category(category)
        all_jobs.extend(jobs)

    # Usuwamy duplikaty po polu 'id' (oferta mogła się pojawić w kilku kategoriach)
    unique_jobs = {job["id"]: job for job in all_jobs}.values()
    unique_jobs = list(unique_jobs)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = RAW_DATA_DIR / f"jobs_{timestamp}.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(list(unique_jobs), f, ensure_ascii=False, indent=2)

    print(f"\nZapisano {len(unique_jobs)} unikalnych ofert do: {output_path}")


if __name__ == "__main__":
    main()
