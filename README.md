# IT Job Market Pipeline

Data pipeline + prosty model ML analizujący rynek ofert pracy IT (remote),
oparty o publiczne API [Remotive](https://remotive.com/).

## Cel projektu

Jako osoba aktualnie szukająca pracy w IT, postanowiłem zbudować własny,
mały pipeline analityczny, żeby lepiej zrozumieć rynek: jakie technologie
pojawiają się najczęściej w ofertach, jak wyglądają widełki płacowe,
i czy da się z tych danych coś sensownie przewidzieć.

Projekt obejmuje cały cykl: pozyskanie danych → czyszczenie → baza
relacyjna → analiza SQL → model ML → prosty dashboard.

## Status: 🚧 W budowie (dzień 1/7)

- [x] Dzień 1 — pobieranie danych z API Remotive
- [ ] Dzień 2 — czyszczenie danych + projekt schematu bazy
- [ ] Dzień 3 — ETL do PostgreSQL/SQLite + zapytania SQL
- [ ] Dzień 4 — feature engineering + baseline model ML
- [ ] Dzień 5 — ewaluacja i poprawa modelu
- [ ] Dzień 6 — dashboard w Streamlit
- [ ] Dzień 7 — dopracowanie, dokumentacja, finalne README

## Struktura projektu

```
it-job-market-pipeline/
├── data/
│   ├── raw/          # surowe dane z API (nie są commitowane)
│   └── processed/    # oczyszczone dane
├── scripts/          # skrypty ETL
├── sql/              # zapytania SQL, schemat bazy
├── notebooks/        # eksploracja danych, eksperymenty ML
├── models/           # zapisane modele (nie są commitowane)
└── requirements.txt
```

## Jak uruchomić (dzień 1)

```bash
pip install -r requirements.txt
python scripts/fetch_jobs.py
```

To pobierze aktualne oferty pracy z kategorii `software-dev` i `data`
i zapisze je jako plik JSON w `data/raw/`.

## Źródło danych

[Remotive Public API](https://github.com/remotive-com/remote-jobs-api) —
darmowe, bez klucza API. Dane odświeżane maksymalnie kilka razy dziennie.

## Autor

Michał Mańkowski — [GitHub](https://github.com/mannk013)
