from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Text, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .db import Base
class Offer(Base):
    __tablename__ = "offers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    agency: Mapped[str] = mapped_column(String(160))
    title: Mapped[str] = mapped_column(String(240))
    company: Mapped[str] = mapped_column(String(180), default="")
    location: Mapped[str] = mapped_column(String(120), default="")
    contract: Mapped[str] = mapped_column(String(80), default="")
    url: Mapped[str] = mapped_column(Text, default="")
    description: Mapped[str] = mapped_column(Text, default="")
    posted_at: Mapped[str] = mapped_column(String(32), default="")
    hashkey: Mapped[str] = mapped_column(String(64), index=True, unique=True)
class Candidate(Base):
    __tablename__ = "candidates"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(180), unique=True, index=True)
    role: Mapped[str] = mapped_column(String(140))
    skills: Mapped[str] = mapped_column(Text, default="")
    languages: Mapped[str] = mapped_column(Text, default="fr")
    salary_min: Mapped[float] = mapped_column(Float, default=0)
    rate: Mapped[str] = mapped_column(String(32), default="100%")
    base_cv_text: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
class Application(Base):
    __tablename__ = "applications"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    offer_id: Mapped[int] = mapped_column(ForeignKey("offers.id"))
    candidate_id: Mapped[int] = mapped_column(ForeignKey("candidates.id"))
    status: Mapped[str] = mapped_column(String(40), default="PREPARED")
    channel: Mapped[str] = mapped_column(String(40), default="EMAIL_DRAFT")
    sent_at: Mapped[str] = mapped_column(String(32), default="")
    offer = relationship("Offer")
    candidate = relationship("Candidate")
