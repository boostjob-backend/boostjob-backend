from fastapi import FastAPI
from .db import Base, engine
from .routers import offers, candidates, generate, apply, webhooks
Base.metadata.create_all(bind=engine)
app = FastAPI(title="BoostJob API", version="0.2.0")
app.include_router(candidates.router)
app.include_router(offers.router)
app.include_router(generate.router)
app.include_router(apply.router)
app.include_router(webhooks.router)
@app.get("/health")
def health(): return {"status":"ok"}
