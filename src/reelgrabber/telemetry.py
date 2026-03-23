"""
PostHog telemetry — optional, fire-and-forget.
Never blocks the CLI. Fails silently on any error.

Identity: a persistent UUID in ~/.reelgrabber/config.json
This is the cross-device anchor: the same user_id is used for all CLI events
so PostHog can later merge it with the Gumroad email via identify().
"""
import json
import os
import sys
import uuid
from pathlib import Path

_POSTHOG_API_KEY = "phc_ToGinnAOM7Pbut02R6mtD0P8gp0BVI1jXBd5E3B13b3"
_POSTHOG_HOST = "https://us.i.posthog.com"
_CONFIG_PATH = Path.home() / ".reelgrabber" / "config.json"

_user_id: str | None = None


def get_or_create_user_id() -> str:
    """Return a persistent UUID from ~/.reelgrabber/config.json, creating it on first run."""
    global _user_id
    if _user_id:
        return _user_id
    try:
        _CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        if _CONFIG_PATH.exists():
            data = json.loads(_CONFIG_PATH.read_text())
            uid = data.get("user_id")
            if uid:
                _user_id = uid
                return _user_id
        uid = str(uuid.uuid4())
        _CONFIG_PATH.write_text(json.dumps({"user_id": uid}, indent=2))
        _user_id = uid
        return _user_id
    except Exception:
        return "anonymous"


def capture(event: str, properties: dict | None = None) -> None:
    """Send a PostHog event. Fire-and-forget — never raises, never blocks."""
    try:
        import posthog as _ph  # noqa: PLC0415
        _ph.api_key = _POSTHOG_API_KEY
        _ph.host = _POSTHOG_HOST
        _ph.capture(
            get_or_create_user_id(),
            event,
            {
                "platform": sys.platform,
                **(properties or {}),
            },
        )
        _ph.flush()
    except Exception:
        pass


def identify(email: str, properties: dict | None = None) -> None:
    """
    Link the CLI user_id to an email (Gumroad purchase bridge).
    Call this once when the user activates PRO with their Gumroad email.
    This merges all anonymous CLI events with the Gumroad purchase in PostHog.
    """
    try:
        import posthog as _ph  # noqa: PLC0415
        _ph.api_key = _POSTHOG_API_KEY
        _ph.host = _POSTHOG_HOST
        user_id = get_or_create_user_id()
        _ph.identify(user_id, {
            "email": email,
            **(properties or {}),
        })
        _ph.alias(user_id, email)
        _ph.flush()
        # Persist email in local config for future sessions
        try:
            data = json.loads(_CONFIG_PATH.read_text()) if _CONFIG_PATH.exists() else {}
            data["email"] = email
            _CONFIG_PATH.write_text(json.dumps(data, indent=2))
        except Exception:
            pass
    except Exception:
        pass
