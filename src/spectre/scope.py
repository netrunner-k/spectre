"""Initial safety boundary: explicit IPv4 or IPv6 loopback URLs only."""
from ipaddress import ip_address
from urllib.parse import urlsplit


def validate_target(url: str) -> str:
    if any(ord(c) < 33 or ord(c) == 127 for c in url):
        raise ValueError("Whitespace and control characters are not allowed")
    parts = urlsplit(url)
    if parts.scheme != "http" or not parts.hostname:
        raise ValueError("An explicit HTTP URL is required")
    if parts.username is not None or parts.password is not None or parts.fragment:
        raise ValueError("Credentials and fragments are not allowed")
    if not ip_address(parts.hostname).is_loopback:
        raise ValueError("This release supports loopback IP literals only")
    if parts.port is not None and not 1 <= parts.port <= 65535:
        raise ValueError("Invalid port")
    return url
