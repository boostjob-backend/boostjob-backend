import csv, hashlib
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..db import SessionLocal
from ..models import Offer
def hash_offer(title, company, location, description):
    key = f"{title}|{company}|{location}|{description}".encode("utf-8")
    return hashlib.sha1(key).hexdigest()
def ingest_from_csv(csv_path: str):
    db: Session = SessionLocal()
    added = 0
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            hk = hash_offer(row.get("title",""), row.get("company",""), row.get("location",""), row.get("description",""))
            exists = db.execute(select(Offer).where(Offer.hashkey == hk)).scalar_one_or_none()
            if exists: continue
            o = Offer(agency=row.get("agency",""), title=row.get("title",""), company=row.get("company",""),
                      location=row.get("location",""), contract=row.get("contract",""),
                      url=row.get("url",""), description=row.get("description",""),
                      posted_at=row.get("posted_at",""), hashkey=hk)
            db.add(o); added += 1
    db.commit(); return added
