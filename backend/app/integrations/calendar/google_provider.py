from app.integrations.calendar.base import CalendarProvider


class GoogleCalendarProvider(CalendarProvider):
    """Placeholder da integracao Google Calendar para evolucao com OAuth."""

    def create_event(self, user_id: str, event: dict) -> dict:
        return {"provider": "google", "user_id": user_id, "event": event, "status": "queued"}

    def list_events(self, user_id: str, start: str, end: str) -> list[dict]:
        return []

    def delete_event(self, user_id: str, event_id: str) -> bool:
        return True


def build_provider(connection: str = "google") -> CalendarProvider:
    if connection == "google":
        return GoogleCalendarProvider()
    raise ValueError(f"Calendar provider nao suportado: {connection}")
