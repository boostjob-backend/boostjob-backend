from pydantic import BaseModel, Field
from typing import List
class CandidateCreate(BaseModel):
    email: str
    role: str
    skills: List[str] = Field(default_factory=list)
    languages: List[str] = Field(default_factory=lambda: ["fr"])
    salary_min: float = 0
    rate: str = "100%"
    base_cv_text: str = ""
class OfferOut(BaseModel):
    id: int
    agency: str
    title: str
    company: str
    location: str
    contract: str
    url: str
    description: str
    posted_at: str
    score: int = 0
class GenerateOut(BaseModel):
    cv_pdf: str
    lm_pdf: str
