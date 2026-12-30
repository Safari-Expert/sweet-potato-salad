# Upload a catalog file or agency logo

Use `prepare_file_upload` for one approved file. The client must be able to read the original and send HTTPS requests. Keep the bytes out of chat and model-generated tool arguments. A local file can go straight to MeisterCRM.

## Prepare one transfer

Check the workspace, user-selected file and exact target. Use [Approval gates](../approval-gates.md) before preparing a replacement, PDF attachment or agency addition. Inspect the original, confirm its format and get its byte count locally. Save a new catalog item first to obtain its ID.

Check the name and contents first. If either includes identity documents, restricted identifiers, payment details, credentials or unrelated customer data, stop and request a clean original. Never repeat a sensitive filename in a report.

Start [the local helper](../../scripts/upload_file.py) from the Meister Operator skill directory with Python 3.10+ and keep it running. The default origin is `https://app.meistercrm.com`. For a staging or development connection add `--origin https://staging.meistercrm.com` or `--origin https://dev.meistercrm.com` respectively. Use only the origin of the authorized connection.

```sh
python -I -B scripts/upload_file.py "path/to/original.jpg"
```

The first output line contains `size` (bytes) and a fresh public `upload_challenge`. Pass both fields unchanged to `prepare_file_upload` with the reviewed `filename` (basename only), `purpose`, exact `mime_type` and the fields for one row below. Send no file contents, local path or private verifier to MCP. Never invent or reuse the challenge.

| Purpose | Additional arguments | Original file |
| --- | --- | --- |
| `gallery` | `kind` and master `id` for an activity, hotel, room, flight (airline master) or transfer | JPEG, PNG or WebP up to 10 MiB |
| `replace` | Same master, current `gallery_version`, one-based `position` and `confirmed: true` from the [approved gallery edit](master-records.md#remove-or-replace-a-gallery-slide) | Same as gallery |
| `destination` | `kind` of `country` or `location`, reference `id` and `slot` of `hero`, `main_pictures` or `ending` | JPEG, PNG or WebP up to 5 MiB and 32 million pixels |
| `contract_stage` | Omit the target. Staging alone leaves the catalog unchanged. | XLSX up to 8 MiB or PDF up to 5 MiB |
| `contract_pdf` | Approved owner `kind`, `id` and `confirmed: true` | PDF up to 5 MiB |
| `agency_logo` | `workspace_id`, `confirmed: true` and the approved [`add_agency_reference` contact](../workspace-and-settings.md#agency-references). Omit `kind` and `id`. | PNG or SVG up to 1 MiB |

Use `image/jpeg`, `image/png`, `image/webp`, `image/svg+xml`, `application/pdf` or `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`. Include `contract_workflow: true` only for contract work on a gallery, replacement or location photo.

## Transfer the original

1. Check the returned `upload_challenge`, `filename`, `mime_type`, `size`, `max_bytes` and exact `/mcp/upload` URL on the connected origin. Each connection allows five pending requests. Finish one transfer before requesting the next for the same gallery.
2. Within five minutes, write the tool result's `data` object containing `upload_request_id` as one compact JSON line followed by a newline to the **same running process** on stdin. The helper sends the original bytes in one HTTPS PUT and prints a receipt. It keeps its private verifier in memory. Never ask for a password, cookie, OAuth token or verifier.
3. If the host cannot keep stdin open, start the helper with `--reply-file PATH` pointing to an unused path in a private temporary directory. After preparation, write only the public `data` object to a sibling file and atomically rename it to PATH. Read the receipt from the original process and remove the temporary reply. Do not start a second helper to finish a transfer.
4. Verify the receipt before moving to the next file. The PUT saves the photo, attaches the PDF or adds the agency with its logo. Check the returned `file_id` on the same record or read back the replacement position and gallery version. For staging, compare `size` and `sha256` with the source and use the temporary `file_id` for [validation or attachment](import-export.md). Never repeat a completed write.

## Recover without changing the source

On HTTP 413, report whether the file exceeds its byte limit or needs more memory to decode than the server can provide. Ask for a different original. On HTTP 503 with `image_processing_busy`, let the user know that image processing is busy. Respect `Retry-After` before a confirmed retry.

If a request may have been sent, inspect the saved record before retrying. After expiry or a failed attempt restart the helper and prepare a fresh request only for missing work. Record the step, HTTP status, safe error code and request ID when available. If no request was made, say so. Report verified files separately from pending ones.

When the tool or private file transfer is unavailable, leave the file pending and suggest the matching CRM gallery or file control. Never resize, recompress or publicly host the file to complete a transfer. The CRM catalog form accepts up to five new files in a save.
