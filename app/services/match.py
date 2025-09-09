def kw_overlap(text: str, skills: list[str]) -> float:
    if not text or not skills: return 0.0
    t = text.lower()
    hits = sum(1 for s in skills if s.lower() in t)
    return hits / max(1, len(skills))
def simple_score(offer: dict, candidate: dict) -> int:
    txt = f"{offer.get('title','')} {offer.get('description','')}"
    kwo = kw_overlap(txt, candidate.get('skills', [])) * 60
    langs = [l.lower() for l in candidate.get('languages', [])]
    lang_bonus = 20 if ("fr" in txt.lower() or "fran" in txt.lower()) and ("fr" in langs) else 0
    loc_bonus = 0
    rate_bonus = 10 if candidate.get('rate','') in (offer.get('contract','')) else 0
    return int(min(100, kwo + lang_bonus + loc_bonus + rate_bonus))
