from fastapi import APIRouter, HTTPException

from app.integrations.calendar.google_provider import build_provider

router = APIRouter(prefix="/calendar/google", tags=["google-calendar"])


@router.post("/connect")
def connect_google() -> dict:
    return {"message": "Endpoint pronto para iniciar OAuth Google Calendar"}


@router.get("/callback")
def google_callback(code: str | None = None) -> dict:
    return {"message": "Callback recebido", "code": code}


@router.post("/events")
def create_google_event(payload: dict) -> dict:
    try:
        provider = build_provider("google")
        event = provider.create_event(user_id="demo-user", event=payload)
        return {"success": True, "event": event}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
