from fastapi import APIRouter, Query

from app.integrations.n8n.webhook import publish_to_n8n

router = APIRouter(prefix="/webhooks/whatsapp", tags=["whatsapp"])


@router.get("")
def verify_webhook(
    hub_mode: str = Query(alias="hub.mode"),
    hub_challenge: str = Query(alias="hub.challenge"),
    hub_verify_token: str = Query(alias="hub.verify_token"),
) -> str:
    return hub_challenge


@router.post("")
async def receive_whatsapp(payload: dict) -> dict:
    n8n_result = await publish_to_n8n({"source": "whatsapp", "payload": payload})
    return {"received": True, "n8n": n8n_result}
