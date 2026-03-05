import secrets

import httpx
from decouple import config

# ── Open API (v1) ────────────────────────────────────────────────────────────

TICKTICK_API_BASE = "https://api.ticktick.com/open/v1"
TICKTICK_API_KEY = config("TICKTICK_API_KEY")
HEADERS = {
    "Authorization": f"Bearer {TICKTICK_API_KEY}",
    "Content-Type": "application/json",
}

# ── Internal API (v2) — needed for project groups/folders ────────────────────

TICKTICK_V2_BASE = "https://api.ticktick.com/api/v2"

# Auth: either a session token directly, or username/password for login.
# For Google OAuth accounts, password login may not work — use TICKTICK_V2_TOKEN instead.
TICKTICK_V2_TOKEN = config("TICKTICK_V2_TOKEN", default="")
TICKTICK_USERNAME = config("TICKTICK_USERNAME", default="")
TICKTICK_PASSWORD = config("TICKTICK_PASSWORD", default="")

_v2_token: str | None = None

V2_USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:95.0) Gecko/20100101 Firefox/95.0"
V2_X_DEVICE = (
    '{"platform":"web","os":"OS X","device":"Firefox 95.0",'
    '"name":"ticktick-mcp","version":4531,'
    '"id":"mcp_' + secrets.token_hex(10) + '",'
    '"channel":"website","campaign":"","websocket":""}'
)

V2_HEADERS = {
    "User-Agent": V2_USER_AGENT,
    "x-device": V2_X_DEVICE,
    "Content-Type": "application/json",
}


def get_v2_token() -> str:
    """Return V2 session token. Tries TICKTICK_V2_TOKEN first, then login."""
    global _v2_token
    if _v2_token is not None:
        return _v2_token

    if TICKTICK_V2_TOKEN:
        _v2_token = TICKTICK_V2_TOKEN
        return _v2_token

    if not TICKTICK_USERNAME or not TICKTICK_PASSWORD:
        raise RuntimeError(
            "V2 API requires either TICKTICK_V2_TOKEN or "
            "TICKTICK_USERNAME + TICKTICK_PASSWORD in .env."
        )

    url = f"{TICKTICK_V2_BASE}/user/signon"
    response = httpx.post(
        url,
        json={"username": TICKTICK_USERNAME, "password": TICKTICK_PASSWORD},
        params={"wc": True, "remember": True},
        headers=V2_HEADERS,
        timeout=15.0,
    )
    if response.status_code != 200:
        raise RuntimeError(f"V2 login failed: {response.status_code} {response.text}")

    _v2_token = response.json()["token"]
    return _v2_token


def v2_cookies() -> dict[str, str]:
    """Return cookies dict for V2 API requests."""
    return {"t": get_v2_token()}
