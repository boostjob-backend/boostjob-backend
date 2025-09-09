from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Offer, Candidate
from ..schemas import OfferOut
from ..services.match import simple_score
router = APIRouter(prefix="/offers", tags=["offers"])
@router.get("", response_model=list[OfferOut])
def list_offers(min_score: int = 0, email: str = "", db: Session = Depends(get_db)):
    cand = db.query(Candidate).filter_by(email=email).first() if email else None
    out: list[OfferOut] = []
    for o in db.query(Offer).order_by(Offer.id.desc()).limit(200).all():
        score = 0
        if cand:
            score = simple_score({"title": o.title, "description": o.description, "location": o.location, "contract": o.contract},
                                 {"skills": cand.skills.split(",") if cand.skills else [],
                                  "languages": cand.languages.split(",") if cand.languages else [],
                                  "preferred_location": "", "rate": cand.rate})
            if score < min_score: continue
        out.append(OfferOut(id=o.id, agency=o.agency, title=o.title, company=o.company, location=o.location,
                            contract=o.contract, url=o.url, description=o.description, posted_at=o.posted_at, score=score))
    return out
