# Upload catalog photos and contract files

Start with the exact catalog master and the source file. For a licensed website photo, use the host's supported image or file tool to retrieve the image bytes and inspect the picture. A webpage, login screen or thumbnail can be returned even when a URL looks like the original image. For a private supplier PDF or workbook, read the approved file from the customer's workspace. Keep contract documents in that private workflow.

## Preserve photo quality

Send the original photo at its original resolution. Never resize, recompress or convert it locally to fit a tool call. Never upload a thumbnail, preview or screenshot as a replacement. Core handles gallery optimization after upload.

If a photo exceeds the stated limits, the client cannot send the complete data URI, or Core rejects the image, leave that photo pending. Report the filename, target record and ID, source dimensions and byte count when available, and the exact error or request ID. Distinguish verified uploads from pending photos. Never infer a pixel limit from a failed transfer.

## Remove or replace a gallery slide

Use `get_catalog_gallery` on the saved activity, flight (airline master), hotel, room or transfer. Match the slide by one-based position and file details. Follow [Approval gates](approval-gates.md) for the exact changes, including any cover change. A missing file ID alone does not prove a slide is broken.

With `catalog.view` and `catalog.update`, call `edit_catalog_gallery` for one approved position. Pass the same `kind` and `id`, the latest `gallery_version`, `position`, `confirmed: true` and `contract_workflow: true` for contract work. Use `action: "remove"` without image data or `action: "replace"` with one original photo under the gallery limits below. Either can target a video. A replacement keeps its position.

Check the result and use the returned version for the next edit, working from the highest position down. Re-read after a timeout or stale version and confirm any changed targets. Leave uncertain matches pending. Never delete the master or overwrite its full gallery to remove a slide.

## Send the bytes

| Asset | MCP call and input | Limits and checks |
| --- | --- | --- |
| Catalog gallery photo | Call `attach_catalog_image` for a hotel, room, activity, flight or transfer. For a flight, use the airline master ID and verify `file_id` in `airline_photo_id`. Set `contract_workflow: true` and send one complete data URI in `image_data`. | JPEG, PNG or WebP, up to **10 MiB** (10,485,760 bytes) before base64 encoding. Core converts JPEG and PNG to 800-pixel-wide WebP at quality 75. Existing WebP bytes pass through. |
| Destination photo | Call `attach_catalog_image` or `attach_destination_image` with the country or location ID, its named slot and one complete data URI in `image_data`. Set `contract_workflow: true` for a location in a contract workflow. Omit it for a country. | JPEG, PNG or WebP, up to 5 MiB decoded and 32 million pixels. |
| Original contract PDF | `stage_catalog_contract_file` with the plain filename and standard base64 in `content_base64`. | Up to 5 MiB. The decoded original must start with `%PDF-`. |
| Reviewed rate workbook | Stage the final XLSX using the same filename and base64 fields. | Up to 8 MiB at staging. Validation applies the size limit for the target catalog kind. Preserve both the Contracts and Original sheets. |

With a file-capable client, build the tool argument directly from the file in memory. For example, in Python:

```python
from base64 import b64encode
from pathlib import Path

photo = Path("room.jpg").read_bytes()  # verified JPEG
image_data = "data:image/jpeg;base64," + b64encode(photo).decode("ascii")

document = Path("supplier.pdf")
original = document.read_bytes()
stage_args = {
    "filename": document.name,
    "content_base64": b64encode(original).decode("ascii"),
}
```

Pass the generated value directly to the connected tool. MeisterCRM's current photo tools take image bytes in the data URI. Passing a URL, a local path, a chat attachment ID or a shortened base64 string in that field fails. Document staging takes the encoded bytes alone, without a data-URI prefix. If the client cannot transfer an eligible original, report the failure and direct the user to the matching CRM gallery or file upload control. Keep the payload out of user-facing messages.

## Verify the result and recover

- **Photo.** Read the same master and verify the returned file ID in the intended gallery or destination slot. Catalog JPEGs and PNGs are saved as WebP, so their stored bytes can differ from the source. After a timeout, check the saved record before retrying with the same source bytes. For a format error, verify the photo opens and that the data URI declares its actual MIME type.
- **Photo processing.** If Core reports insufficient decoding memory, report the error and keep the original pending. If the compressor is busy (HTTP 503), check the gallery and retry the same file if it is missing.
- **Document.** Compare the staging receipt's `size` and `sha256` with the original bytes. Reuse its temporary `file_id` on the same connection during the returned lifetime (currently 30 minutes). For a PDF, obtain approval for the exact document and target, attach it with `attach_catalog_contract_pdf`, and verify the **attachment** file ID on that master. For XLSX, validate, review the result with the user, and commit the approved validation. See [catalog import and attachment](catalog-workflow.md#import-and-attachment).
- **Request too large (HTTP 413).** Base64 adds about one third to the file size before the JSON envelope. A client or gateway can reject an upload that fits the decoded file limit. Stop the failed transfer and report the filename, byte count, step and error. For a file within the stated limits, suggest the CRM upload control with the same original.
