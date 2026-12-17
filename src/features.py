from urllib.parse import urlsplit
import ipaddress
import re

SUSPICIOUS_WORDS = (
    "login", "verify", "account", "update", "secure", "bank",
    "signin", "password", "confirm", "wallet", "billing", "free"
)

def extract_features(url):
    """Return numeric URL-only features in a stable order for model training and prediction."""
    raw = str(url).strip()
    if not raw:
        raise ValueError("URL cannot be empty.")
    candidate = raw if "://" in raw else "http://" + raw
    parsed = urlsplit(candidate)
    host = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""

    try:
        ipaddress.ip_address(host)
        has_ip = 1
    except ValueError:
        has_ip = 0

    return {
        "url_length": len(raw),
        "hostname_length": len(host),
        "path_length": len(path),
        "dot_count": raw.count("."),
        "hyphen_count": raw.count("-"),
        "at_count": raw.count("@"),
        "digit_count": sum(ch.isdigit() for ch in raw),
        "has_ip": has_ip,
        "uses_https": int(parsed.scheme.lower() == "https"),
        "subdomain_count": max(0, len(host.split(".")) - 2),
        "query_length": len(query),
        "suspicious_keyword_count": sum(bool(re.search(r"(?i)" + re.escape(word), raw)) for word in SUSPICIOUS_WORDS),
    }
