import csv
from app.services.ingest import ingest_from_csv
CSV_PATH = "data/offers_sample.csv"
added = ingest_from_csv(CSV_PATH)
print(f"Ingested offers: {added}")
