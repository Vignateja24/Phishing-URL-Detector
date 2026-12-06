
from urllib.parse import urlparse
import re

def check_url(url):
    score = 0
    reasons = []

    parsed = urlparse(
        url if "://" in url else "https://" + url
    )

    domain = parsed.netloc.lower()

    if parsed.scheme != "https":
        score += 1
        reasons.append("URL does not use HTTPS")

    if len(url) > 75:
        score += 1
        reasons.append("Unusually long URL")

    if "@" in url:
        score += 2
        reasons.append("Contains @ symbol")

    if re.search(r"\d+\.\d+\.\d+\.\d+", domain):
        score += 2
        reasons.append("Uses an IP address")

    if domain.count("-") >= 2:
        score += 1
        reasons.append("Multiple hyphens in domain")

    status = "Suspicious" if score >= 3 else "No obvious warning signs"

    return {
        "status": status,
        "score": score,
        "reasons": reasons
    }
