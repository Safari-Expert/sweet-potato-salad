# Upload catalog photos and contract files

Start with the exact catalog master and the source file. For a licensed website photo, use the host's supported image or file tool to retrieve the image bytes and inspect the picture. A webpage, login screen or thumbnail can be returned even when a URL looks like the original image. For a private supplier PDF or workbook, read the approved file from the customer's workspace. Keep contract documents in that private workflow.

## Preserve photo quality

Send the original photo at its original resolution. Never resize, recompress or convert it locally to fit a tool call. Never upload a thumbnail, preview or screenshot as a replacement. Core handles gallery optimization after upload.

If a photo exceeds the stated limits, the client cannot transfer the original, or Core rejects the image, leave that photo pending. Report the target record and ID, source dimensions and byte count when available, and the safe error or request ID. Distinguish verified uploads from pending photos. Never infer a pixel limit from a failed transfer.

## Send a local file

Check the name and contents first. If either includes identity documents, restricted identifiers, payment details, credentials or unrelated customer data, stop and request a clean original. Never repeat a sensitive filename in a report.

Call `prepare_file_upload` with `purpose`, `filename` (basename), `mime_type` and `size` in bytes. Follow [Approval gates](approval-gates.md) before preparing a replacement or PDF attachment.

| Purpose | Target and operation | Limits and checks |
| --- | --- | --- |
| `gallery` | Supply the hotel, room, activity, flight or transfer `kind` and master `id`. For a flight, use the airline master ID and verify `file_id` in `airline_photo_id`. | Original JPEG, PNG or WebP up to 10 MiB. Core converts JPEG and PNG to 800-pixel-wide WebP at quality 75. Existing WebP bytes pass through. |
| `replace` | Use the same master fields and confirm the exact slide as described below. | Same limits as `gallery`. |
| `destination` | Supply the country or location `kind`, reference `id` and named `slot`. | Original JPEG, PNG or WebP up to 5 MiB and 32 million pixels. |
| `contract_stage` | Omit the target. Preserve the Contracts and Original sheets for a rate workbook. | PDF up to 5 MiB or XLSX up to 8 MiB. Validation applies the size limit for the target catalog kind. |
| `contract_pdf` | Supply the approved owner's `kind`, `id` and `confirmed: true`. The PUT attaches the PDF directly. Check the returned attachment ID on the master. | Original PDF up to 5 MiB beginning with `%PDF-`. |

Include `contract_workflow: true` for a gallery, replacement or location photo in this workflow. Omit it for a country or document.

Follow **Meister Operator → File uploads** for the bundled `scripts/upload_file.py` helper. Give it only the local path as an argument and pipe the fresh ticket object privately over stdin. With direct file transfer support, send one raw PUT to the ticket's `upload_url` on the connected MeisterCRM HTTPS origin at `/mcp/upload` with `Authorization: Bearer <upload_token>` and the exact `Content-Type` and `Content-Length`. Use each ticket once within five minutes. A connection allows five unclaimed tickets. Disable redirects and retries. Keep tokens and bytes out of chat, logs, command lines and saved scripts. Check the receipt and saved record before continuing.

## Remove or replace a gallery slide

Use `get_catalog_gallery` on the saved activity, flight (airline master), hotel, room or transfer. Match the slide by one-based position and file details. Follow [Approval gates](approval-gates.md) for the exact changes, including any cover change. A missing file ID alone does not prove a slide is broken.

With `catalog.view` and `catalog.update`, use one approved position per edit. Pass the same `kind` and `id`, the latest `gallery_version`, `position`, `confirmed: true` and `contract_workflow: true` for contract work. For a replacement, use `purpose: "replace"` and PUT the original photo. For removal call `edit_catalog_gallery` with `action: "remove"`. Either can target a video. A replacement keeps its position.

Check the saved slides and use the latest version for the next edit, working from the highest position down. Re-read after a timeout or stale version and confirm any changed targets. Leave uncertain matches pending. Never delete the master or overwrite its full gallery to remove a slide.

## Verify the result and recover

- **Photo.** Read the same master and verify the returned file ID in the intended gallery or destination slot. Catalog JPEGs and PNGs are saved as WebP, so their stored bytes can differ from the source. For a format error, verify the photo opens and the ticket declares its actual MIME type.
- **Staged document.** Compare the staging receipt's `size` and `sha256` with the original bytes. Reuse its temporary `file_id` on the same connection during the returned lifetime (currently 30 minutes). For a staged PDF, obtain approval for the exact document and target, attach it with `attach_catalog_contract_pdf`, and verify the **attachment** file ID on that master. For XLSX, validate, review the result with the user, and commit the approved validation. See [catalog import and attachment](catalog-workflow.md#import-and-attachment).
- **Failed or uncertain transfer.** Report the target, step, byte count, HTTP status, safe error code and request ID when available. If no request went out, say so. Inspect the saved record before obtaining a fresh ticket for missing work. If the file exceeds its limit or processing fails, leave it pending. For an eligible original the client cannot send, suggest the CRM upload control.
