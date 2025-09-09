from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from datetime import datetime
def make_pdf_cv(path: str, candidate: dict, offer: dict):
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4
    c.setFont("Helvetica-Bold", 18)
    c.drawString(2*cm, h-2.5*cm, f"CV — {candidate.get('email','Candidat')}")
    c.setFont("Helvetica", 12)
    c.drawString(2*cm, h-3.5*cm, f"Rôle ciblé : {candidate.get('role','')} ")
    c.drawString(2*cm, h-4.2*cm, f"Compétences : {', '.join(candidate.get('skills', []))}")
    c.drawString(2*cm, h-4.9*cm, f"Langues : {', '.join(candidate.get('languages', []))}")
    c.drawString(2*cm, h-6*cm, "Résumé :")
    text = c.beginText(2*cm, h-6.6*cm)
    text.setFont("Helvetica", 11)
    base = candidate.get('base_cv_text','(à compléter)')
    for line in base.splitlines():
        text.textLine(line)
    c.drawText(text)
    c.setFont("Helvetica", 9)
    c.drawRightString(w-1.2*cm, 1.2*cm, datetime.utcnow().strftime("%Y-%m-%d"))
    c.showPage(); c.save()
def make_pdf_lm(path: str, candidate: dict, offer: dict):
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2*cm, h-2.5*cm, "Lettre de motivation")
    c.setFont("Helvetica", 12)
    lines = [
        f"Entreprise : {offer.get('company','(non précisée)')}",
        f"Poste : {offer.get('title','(non précisé)')} — {offer.get('location','')} ",
        "", "Madame, Monsieur,",
        "Je vous propose ma candidature. Mon profil correspond aux besoins du poste :",
        f"• {', '.join(candidate.get('skills', [])[:3])}",
        "Je reste à votre disposition pour un entretien.", "Cordialement,"
    ]
    y = h - 3.5*cm
    for ln in lines: c.drawString(2*cm, y, ln); y -= 16
    c.setFont("Helvetica", 9); c.drawRightString(w-1.2*cm, 1.2*cm, "Généré par BoostJob")
    c.showPage(); c.save()
