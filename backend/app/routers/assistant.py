from fastapi import APIRouter

from app.integrations.llm.client import get_llm_provider_status

router = APIRouter(prefix="/assistant", tags=["assistant"])


@router.post("/test")
def assistant_test(message: dict) -> dict:
    text = str(message.get("message", "")).strip()
    intent = "unknown"
    if "hoje" in text.lower():
        intent = "query_schedule"
    elif "cancela" in text.lower():
        intent = "cancel_appointment"
    elif text:
        intent = "create_appointment"

    return {
        "intent": intent,
        "extracted_data": {"raw_text": text},
        "missing_fields": [],
        "recommended_action": "confirm_create" if intent == "create_appointment" else "respond",
        "llm": get_llm_provider_status(),
    }
