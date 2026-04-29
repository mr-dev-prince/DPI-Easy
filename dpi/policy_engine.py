from dpi.stats_engine import increment_blocked_events

BLOCKED_PATHS = [
    "/admin",
    "/config",
    "/private"
]

SUSPICIOUS_KEYWORDS = [
    "password",
    "token",
    "secret",
    "apikey"
]


def evaluate_http_payload(payload):

    payload_lower = payload.lower()

    # -----------------------------
    # Blocked Paths
    # -----------------------------
    for blocked_path in BLOCKED_PATHS:

        if blocked_path in payload_lower:

            print(
                f"[BLOCKED] Restricted Path Access Attempt: {blocked_path}"
            )
            increment_blocked_events()

    # -----------------------------
    # Suspicious Keywords
    # -----------------------------
    for keyword in SUSPICIOUS_KEYWORDS:

        if keyword in payload_lower:

            print(
                f"[ALERT] Suspicious Keyword Detected: {keyword}"
            )
