from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Offer, Candidate, Application
from ..services.email import create_email_draft_placeholder
router = APIRouter(prefix="/apply", tags=["apply"])
@router.post("/{offer_id}")
def prepare_application(offer_id: int, email: str = Body(..., embed=True), db: Session = Depends(get_db)):
    cand = db.query(Candidate).filter_by(email=email).first()
    if not cand: raise HTTPException(404, "Candidate not found")
    offer = db.query(Offer).filter_by(id=offer_id).first()
    if not offer: raise HTTPException(404, "Offer not found")
    subject = f"Candidature — {offer.title} ({offer.company})"
    body = f"Bonjour,\n\nVeuillez trouver ci-joint mon CV et ma lettre pour le poste {offer.title}.\n\nCordialement,\n{cand.email}"
    draft_path = create_email_draft_placeholder("recruteur@example.com", subject, body, attachments=[])
    app = Application(offer_id=offer.id, candidate_id=cand.id, status="PREPARED", channel="EMAIL_DRAFT")
    db.add(app); db.commit()
    return {"ok": True, "draft": draft_path}
