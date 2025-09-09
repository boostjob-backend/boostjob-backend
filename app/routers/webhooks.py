from fastapi import APIRouter, Request
router = APIRouter(prefix="/webhooks", tags=["webhooks"])
@router.post("/stripe")
async def stripe_webhook(req: Request):
    payload = await req.body()
    return {"received": True}
