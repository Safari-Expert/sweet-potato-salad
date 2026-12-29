"""Upload one approved local file while keeping the verifier in this process."""

import argparse
import hashlib
import http.client
import json
import os
import re
import secrets
import stat
import sys
import time
from pathlib import Path


ORIGINS = {
    f"https://{host}.meistercrm.com": f"{host}.meistercrm.com"
    for host in ("app", "staging", "dev")
}
MAX_REPLY = 16384
LIFETIME = 300
LIMITS = {
    "image/jpeg": 10 << 20,
    "image/png": 10 << 20,
    "image/svg+xml": 1 << 20,
    "image/webp": 10 << 20,
    "application/pdf": 5 << 20,
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": 8 << 20,
}


def read_regular(path, limit):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= limit:
        raise ValueError("Invalid local file")
    with path.open("rb") as source:
        if not os.path.samestat(info, os.fstat(source.fileno())):
            raise ValueError("File replaced")
        data = source.read(info.st_size + 1)
    if len(data) != info.st_size:
        raise ValueError("File size changed")
    return data


def read_reply(path):
    deadline = time.monotonic() + LIFETIME
    if path is None:
        data = sys.stdin.buffer.readline(MAX_REPLY + 1)
    else:
        # A caller without persistent stdin places the public JSON here atomically.
        while True:
            try:
                data = read_regular(path, MAX_REPLY)
                break
            except FileNotFoundError:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise ValueError("Expired reply")
                time.sleep(min(remaining, 0.2))
    if len(data) > MAX_REPLY or time.monotonic() >= deadline:
        raise ValueError("Oversized or expired reply")
    return json.loads(data)


def upload(origin, name, body, verifier, ticket):
    """Only the public request and challenge cross the MCP boundary."""
    request_id = ticket.get("upload_request_id")
    mime = ticket.get("mime_type")
    size = ticket.get("size")
    limit = ticket.get("max_bytes")
    if (
        ticket.get("upload_url") != origin + "/mcp/upload" or ticket.get("method") != "PUT"
        or "upload_token" in ticket or ticket.get("expires_in_seconds") != LIFETIME
        or not isinstance(request_id, str) or not re.fullmatch(r"[a-f0-9]{64}", request_id)
        or name != ticket.get("filename") or size != len(body)
        or mime not in LIMITS or type(size) is not int or type(limit) is not int
        or not 0 < size <= min(limit, LIMITS[mime])
    ):
        raise ValueError("Invalid upload request")

    # One HTTPS request. Never resend credentials or bytes after a redirect or timeout.
    connection = http.client.HTTPSConnection(ORIGINS[origin], timeout=90)
    try:
        connection.request("PUT", "/mcp/upload", body=body, headers={
            "Authorization": f"Bearer {request_id}.{verifier}",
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
            and verifier not in value.lower()
        ):
            receipt[key] = value
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--origin", choices=ORIGINS, default="https://app.meistercrm.com")
    parser.add_argument("--reply-file", type=Path, help="Wait for a new public JSON file instead of stdin")
    args = parser.parse_args()
    try:
        if args.reply_file and (args.reply_file.exists() or args.reply_file.is_symlink()):
            sys.exit("Choose an unused reply path.")
        body = read_regular(args.file, max(LIMITS.values()))
        verifier = secrets.token_hex(32)
        challenge = hashlib.sha256(verifier.encode("ascii")).hexdigest()
        # Core validates the approved basename. Never echo a local name or path.
        print(json.dumps({"size": len(body), "upload_challenge": challenge}), flush=True)
        ticket = read_reply(args.reply_file)
        if not isinstance(ticket, dict) or ticket.get("upload_challenge") != challenge:
            raise ValueError
        receipt = upload(args.origin, args.file.name, body, verifier, ticket)
    except (ValueError, TypeError, RecursionError):
        sys.exit("Invalid file or upload request. Check the original and prepare a fresh upload.")
    except (OSError, http.client.HTTPException):
        sys.exit("Upload unverified. Check the file, connection and saved record before retrying.")
    print(json.dumps(receipt))
    return 0 if 200 <= receipt["status"] < 300 and ("file_id" in receipt or "gallery_version" in receipt) else 1


if __name__ == "__main__":
    sys.exit(main())
