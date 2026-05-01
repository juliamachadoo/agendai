import httpx

from app.core.config import get_settings


async def publish_to_n8n(payload: dict) -> dict:
    settings = get_settings()
    if not settings.n8n_webhook_url:
        return {"sent": False, "reason": "N8N_WEBHOOK_URL not configured"}

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(settings.n8n_webhook_url, json=payload)
        response.raise_for_status()

    return {"sent": True, "status_code": response.status_code}
