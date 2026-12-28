# Upload a catalog file or agency logo

Use `prepare_file_upload` for one approved file. The client must be able to read the original and send HTTPS requests. Keep the bytes out of chat and model-generated tool arguments. A local file can go straight to MeisterCRM.

## Prepare one transfer

Check the workspace, user-selected file and exact target. Use [Approval gates](../approval-gates.md) before preparing a replacement, PDF attachment or agency addition. Inspect the original, confirm its format and get its byte count locally. Save a new catalog item first to obtain its ID.

Check the name and contents first. If either includes identity documents, restricted identifiers, payment details, credentials or unrelated customer data, stop and request a clean original. Never repeat a sensitive filename in a report.

Call `prepare_file_upload` with `purpose`, `filename` (basename only), `mime_type`, `size` (bytes) and the fields for one row below. Send no file contents or local path.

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

1. Use only a fresh ticket returned by the connected tool for this request. Check that `upload_url` matches the connected MeisterCRM HTTPS origin and exact `/mcp/upload` path. Check `filename`, `mime_type`, `size` and `max_bytes`. Each ticket permits one file and expires after five minutes. Each connection allows five unclaimed tickets. Finish one transfer before requesting the next for the same gallery.
2. With local execution, run `python -I -B scripts/upload_file.py "path/to/original.jpg"` from the Meister Operator skill directory. Pipe the ticket JSON object privately into [the helper](../../scripts/upload_file.py) on standard input and close the pipe. It uses Python 3.10+ and the standard library. The path is the only script argument. Keep the token out of command lines, transcripts, logs and files.
3. If the host can send files directly instead, make one `PUT` with the original bytes as the entire body, `Content-Type` set to the exact MIME type, `Content-Length` set to the byte count and `Authorization: Bearer <upload_token>`. Use only the temporary ticket token. Disable redirects and automatic retries. Never ask for a CRM password, browser cookie or OAuth token.
4. Verify the receipt before moving to the next file. The PUT saves the photo, attaches the PDF or adds the agency with its logo. Check the returned `file_id` on the same record or read back the replacement position and gallery version. For staging, compare `size` and `sha256` with the source and use the temporary `file_id` for [validation or attachment](import-export.md). Never repeat a completed write.

## Recover without changing the source

On HTTP 413, report whether the file exceeds its byte limit or needs more memory to decode than the server can provide. Ask for a different original. On HTTP 503 with `image_processing_busy`, let the user know that image processing is busy. Respect `Retry-After` and use a fresh ticket for a confirmed retry.

If a request may have been sent, inspect the saved record before retrying. After expiry or a failed attempt obtain a new ticket only for missing work. Record the step, HTTP status, safe error code and request ID when available. If no request was made, say so. Report verified files separately from pending ones.

When the tool or private file transfer is unavailable, leave the file pending and suggest the matching CRM gallery or file control. Never resize, recompress or publicly host the file to complete a transfer. The CRM catalog form accepts up to five new files in a save.
