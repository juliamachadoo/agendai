from app.core.config import get_settings


def get_llm_provider_status() -> dict:
    settings = get_settings()
    return {
        "openai_configured": bool(settings.openai_api_key),
        "anthropic_configured": bool(settings.anthropic_api_key),
    }
