"""Collect HTTP response metadata without following redirects or reading bodies."""
from datetime import datetime, timezone
from http.client import HTTPConnection, HTTPException
from urllib.parse import urlsplit
from .scope import validate_target


def collect(url: str, timeout: float = 3.0) -> dict:
    target = validate_target(url)
    parts = urlsplit(target)
    connection = HTTPConnection(parts.hostname, parts.port or 80, timeout=timeout)
    path = parts.path or "/"
    if parts.query:
        path += "?" + parts.query
    result = {"target": target, "observed_at": datetime.now(timezone.utc).isoformat(), "method": "GET"}
    try:
        connection.request("GET", path, headers={"User-Agent": "spectre/0.1.0", "Connection": "close"})
        with connection.getresponse() as response:
            result.update(status=response.status, headers=[{"name": k.lower(), "value": v} for k, v in response.getheaders()])
    except (OSError, HTTPException, UnicodeError) as exc:
        result.update(error={"type": type(exc).__name__, "message": str(exc)})
    finally:
        connection.close()
    return result
