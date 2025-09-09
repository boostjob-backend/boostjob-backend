from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
import os, hashlib
from ..db import get_db
from ..models import Offer, Candidate
from ..schemas import GenerateOut
from ..services.docs import make_pdf_cv, make_pdf_lm
from ..config import STORAGE_DIR
router = APIRouter(prefix="/generate", tags=["generate"])
@router.post("/{offer_id}", response_model=GenerateOut)
def generate_docs(offer_id: int, email: str = Body(..., embed=True), db: Session = Depends(get_db)):
    cand = db.query(Candidate).filter_by(email=email).first()
    if not cand: raise HTTPException(404, "Candidate not found")
    offer = db.query(Offer).filter_by(id=offer_id).first()
    if not offer: raise HTTPException(404, "Offer not found")
    os.makedirs(STORAGE_DIR, exist_ok=True)
    base = f"{STORAGE_DIR}/{offer_id}_{hashlib.sha1(email.encode()).hexdigest()[:6]}"
    cv_path = f"{base}_cv.pdf"; lm_path = f"{base}_lm.pdf"
    make_pdf_cv(cv_path, {"email": cand.email, "role": cand.role, "skills": cand.skills.split(",") if cand.skills else [],
                          "languages": cand.languages.split(",") if cand.languages else [], "base_cv_text": cand.base_cv_text},
                {"title": offer.title, "company": offer.company, "location": offer.location})
    make_pdf_lm(lm_path, {"email": cand.email, "role": cand.role, "skills": cand.skills.split(",") if cand.skills else [],
                          "languages": cand.languages.split(",") if cand.languages else []},
                {"title": offer.title, "company": offer.company, "location": offer.location})
    return GenerateOut(cv_pdf=cv_path, lm_pdf=lm_path)
