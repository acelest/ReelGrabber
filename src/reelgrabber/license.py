"""
Gumroad license verification for ReelGrabber PRO.

Flow:
  1. User buys on Gumroad → receives a license key (XXXX-XXXX-XXXX-XXXX)
  2. User runs: ./reelgrabber --activate XXXX-XXXX-XXXX-XXXX
  3. CLI verifies against Gumroad API → stores result in ~/.reelgrabber/config.json
  4. On every future run: local config check only (no network, instant)

Identity bridge:
  On successful activation, posthog.identify(email) is called to merge
  the anonymous CLI user_id with the Gumroad purchase email.
"""
import json
import os
import requests
from pathlib import Path

_CONFIG_PATH = Path.home() / ".reelgrabber" / "config.json"

# Set this to the Gumroad product permalink once the product is created.
# Found in Gumroad dashboard: Product → Share → short URL slug (e.g. "reelgrabber-pro")
# Can be overridden via env var for testing.
_GUMROAD_PRODUCT_PERMALINK = os.getenv("REELGRABBER_GUMROAD_PRODUCT", "reelgrabber-pro")


def is_pro() -> bool:
    """
    Returns True if PRO is active. Checks in priority order:
    1. REELGRABBER_PRO=1 env var (dev/CI override)
    2. Valid license stored in ~/.reelgrabber/config.json
    """
    if os.getenv("REELGRABBER_PRO") == "1":
        return True
    try:
        if _CONFIG_PATH.exists():
            data = json.loads(_CONFIG_PATH.read_text())
            return data.get("tier") == "pro" and bool(data.get("license_key"))
    except Exception:
        pass
    return False


def activate(license_key: str) -> dict:
    """
    Verify a Gumroad license key against the API and persist it locally if valid.

    Returns:
        {"success": True, "email": "buyer@example.com"}
        {"success": False, "error": "Invalid license key."}
    """
    license_key = license_key.strip().upper()

    try:
        resp = requests.post(
            "https://api.gumroad.com/v2/licenses/verify",
            data={
                "product_permalink": _GUMROAD_PRODUCT_PERMALINK,
                "license_key": license_key,
                "increment_uses_count": "false",
            },
            timeout=10,
        )
        data = resp.json()
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "No internet connection. Check your network and try again."}
    except Exception as e:
        return {"success": False, "error": f"Network error: {e}"}

    if not data.get("success"):
        return {"success": False, "error": data.get("message", "Invalid license key.")}

    email = data.get("purchase", {}).get("email", "")
    purchase_date = data.get("purchase", {}).get("created_at", "")

    # Persist locally — future runs never hit the network
    try:
        _CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        existing = {}
        if _CONFIG_PATH.exists():
            try:
                existing = json.loads(_CONFIG_PATH.read_text())
            except Exception:
                pass
        existing.update({
            "tier": "pro",
            "license_key": license_key,
            "email": email,
            "activated_at": purchase_date,
        })
        _CONFIG_PATH.write_text(json.dumps(existing, indent=2))
    except Exception:
        pass

    # PostHog identity bridge: merge anonymous user_id → Gumroad email
    # This unifies the web funnel + CLI usage into a single person in PostHog
    if email:
        try:
            from reelgrabber.telemetry import identify  # noqa: PLC0415
            identify(email, {"tier": "pro", "license_key": license_key})
        except Exception:
            pass

    return {"success": True, "email": email}


def get_status() -> dict:
    """Return current license status for display."""
    if os.getenv("REELGRABBER_PRO") == "1":
        return {"tier": "pro", "source": "env"}
    try:
        if _CONFIG_PATH.exists():
            data = json.loads(_CONFIG_PATH.read_text())
            if data.get("tier") == "pro" and data.get("license_key"):
                return {
                    "tier": "pro",
                    "source": "license",
                    "email": data.get("email", ""),
                    "key": data["license_key"][:8] + "...",
                }
    except Exception:
        pass
    return {"tier": "free", "source": "none"}
