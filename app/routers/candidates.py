from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Candidate
from ..schemas import CandidateCreate
router = APIRouter(prefix="/candidates", tags=["candidates"])
@router.post("", status_code=201)
def upsert_candidate(payload: CandidateCreate, db: Session = Depends(get_db)):
    cand = db.query(Candidate).filter_by(email=payload.email).first()
    if not cand:
        cand = Candidate(email=payload.email, role=payload.role); db.add(cand)
    cand.role = payload.role; cand.skills = ",".join(payload.skills); cand.languages = ",".join(payload.languages)
    cand.salary_min = payload.salary_min; cand.rate = payload.rate; cand.base_cv_text = payload.base_cv_text
    db.commit(); return {"ok": True}
