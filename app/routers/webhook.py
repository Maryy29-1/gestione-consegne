from fastapi import APIRouter, Request

router = APIRouter()

@router.post("/webhook/corriere")
async def ricevi_webhook(request: Request):
    payload = await request.json()
    print("📦 Webhook ricevuto:", payload)
    return {"message": "Webhook ricevuto correttamente"}
