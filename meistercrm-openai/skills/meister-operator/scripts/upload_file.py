"""PUT a single approved local file using a prepare_file_upload ticket on stdin."""

import http.client
import json
import re
import sys
from pathlib import Path


UPLOAD_HOSTS = {
    f"https://{host}.meistercrm.com/mcp/upload": f"{host}.meistercrm.com"
    for host in ("app", "staging", "dev")
}
LIMITS = {
    "image/jpeg": 10 << 20,
    "image/png": 10 << 20,
    "image/svg+xml": 1 << 20,
    "image/webp": 10 << 20,
    "application/pdf": 5 << 20,
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": 8 << 20,
}


def upload(path, ticket):
    """The local path comes from the caller, never from a remote filename."""
    host = UPLOAD_HOSTS.get(ticket.get("upload_url"))
    token = ticket.get("upload_token")
    mime = ticket.get("mime_type")
    size = ticket.get("size")
    limit = ticket.get("max_bytes")
    if (
        not host or ticket.get("method") != "PUT"
        or not isinstance(token, str) or not re.fullmatch(r"[a-f0-9]{64}", token)
        or mime not in LIMITS or type(size) is not int or type(limit) is not int
        or not 0 < size <= min(limit, LIMITS[mime])
    ):
        raise ValueError("Invalid upload ticket")
    if path.name != ticket.get("filename") or not path.is_file() or path.is_symlink():
        raise ValueError("File does not match ticket")
    with path.open("rb") as source:
        body = source.read(size + 1)
    if len(body) != size:
        raise ValueError("File size changed")

    # One HTTPS request. Never resend credentials or bytes after a redirect or timeout.
    connection = http.client.HTTPSConnection(host, timeout=90)
    try:
        connection.request("PUT", "/mcp/upload", body=body, headers={
            "Authorization": "Bearer " + token,
            "Content-Type": mime,
        })
        response = connection.getresponse()
        status = response.status
        retry_after = response.getheader("Retry-After") if status == 503 else None
        data = response.read(64 * 1024)
    finally:
        connection.close()

    try:
        result = json.loads(data)
    except (ValueError, RecursionError):
        result = {}
    if not isinstance(result, dict):
        result = {}
    # Never print an arbitrary response, a signed link, or the ticket.
    keys = ("file_id", "gallery_version", "size", "sha256", "added", "expires_in_seconds")
    if not 200 <= status < 300:
        keys = ("request_id", "error")
    receipt = {"status": status}
    if isinstance(retry_after, str) and re.fullmatch(r"[1-9][0-9]{0,3}", retry_after):
        receipt["retry_after_seconds"] = int(retry_after)
    for key in keys:
        value = result.get(key)
        if isinstance(value, (bool, int)) or (
            isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9._/-]{1,512}", value)
            and token not in value
        ):
            receipt[key] = value
    return receipt


def main():
    if len(sys.argv) != 2 or sys.stdin.isatty():
        sys.exit("Usage: pipe one private ticket as JSON to upload_file.py FILE")
    try:
        ticket = json.loads(sys.stdin.buffer.read(16384))
        if not isinstance(ticket, dict):
            raise ValueError
        receipt = upload(Path(sys.argv[1]), ticket)
    except (ValueError, TypeError, RecursionError):
        sys.exit("Invalid ticket or mismatched local file. Check filename, format and byte count.")
    except (OSError, http.client.HTTPException):
        sys.exit("Upload unverified. Check the file, connection and saved record before retrying.")
    print(json.dumps(receipt))
    return 0 if 200 <= receipt["status"] < 300 and ("file_id" in receipt or "gallery_version" in receipt) else 1


if __name__ == "__main__":
    sys.exit(main())
