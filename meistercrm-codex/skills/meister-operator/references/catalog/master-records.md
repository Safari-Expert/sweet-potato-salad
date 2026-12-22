# Catalog master records

| MCP tool | How to use it |
| --- | --- |
| `describe_catalog_type` | Choose the [record kind](item-types.md) and look up its current writable fields. |
| `list_catalog_items`, `get_catalog_item` | Search by kind, optional `query` and `offset` and include the hotel’s `parent_id` for room lists. Read the matched ID and establish whether the workspace owns the item. |
| `create_catalog_item`, `update_catalog_item` | Send the intended `fields`. Supply the hotel’s `parent_id` for a new room or the item’s `id` for an update. Read back the saved fields. |
| `attach_catalog_image` | Append a picture to an activity, flight, hotel, room or transfer gallery. For a country or location choose a destination slot. Verify the returned file ID. |
| `delete_catalog_item` | Apply the [deletion gate](../approval-gates.md) for the item and affected children, then verify the removal. |

## Find, create or edit

Search before creating. Create the property before its rooms. For a country or location use the [destination guide](../destination-setup.md) to resolve the geographic reference and initialize its workspace detail when needed. For a supplier workbook or document use [contract files](import-export.md).

- **Hotel and room.** The hotel holds location, supplier, meal plans, tags and pricing settings. Change maximum occupancy and room description on the room. Seasonal prices and supplements belong to the room’s [contracts](contracts.md).
- **Activity.** Set duration in minutes on both `activity_duration_min` and `duration` for consistent catalog and proposal display. For 90 minutes, verify both fields are 90 and the catalog shows 1.5 hours.
- **Transfer.** When editing its fleet, match the registration, make, model and capacity. Preserve all retained vehicles and apply the [removal gate](../approval-gates.md) if the change drops an entry.
- **Flight and add-on.** Route, schedule and fare belong to the airline’s contracts. On an add-on master preserve feature order, translated content, day/global placement and group/person basis.
- **Pricing.** Where supported, currency denominates supplier costs, group pricing sets the unit, and **Ignore proposal markup** controls application of the proposal-wide markup. Use zero-cost only for deliberately free services. Look up an applicable contract for a missing price.

## Hotel contract review and pricing notes

Use the owning hotel’s `ai_source.ai_comment` for the specific unanswered contract question, identifying affected rooms, dates or rates. Read `ai_source.ai_solution` first. Once resolved, replace the question with the next blocker or set `ai_comment` to `""`. Preserve the answer and verify both fields on the hotel. Reserve hotel `notes` for known manual adjustments the saved rates cannot apply. Keep adjustments included in the rates in the workbook’s `Original` sheet.

## Descriptions and pictures for new items

Send the original photo at its original resolution. Never resize, recompress or convert it locally to fit a tool call. Never substitute a thumbnail, preview or screenshot. Core handles gallery optimization after upload.

If the original exceeds the limit, the client cannot transfer the complete data URI, or Core rejects the photo, leave it pending. Report the filename, target record and ID, dimensions and byte count when available, and the exact error or request ID. List verified uploads separately. If the file meets the limits but the client cannot send it, suggest uploading the original through the CRM gallery.

1. Write **250–350 characters inclusive** of verified, customer-facing text per item description in every required language. Count spaces and punctuation in the trimmed description with `len(description.strip())`. Count the title, photo credit and internal notes separately. Give the traveler concrete details about the place, experience or stay.
2. Find an image of the specific item or room type from the operator, supplier or an appropriately licensed source. Retain required attribution. Choose distinct pictures for distinct cards. For example, show an aircraft for the flight, a vehicle for the taxi and a recognizable view for the destination. Repeated days of the same booking can use its existing photo. Label illustrative pictures for unnamed demo services.
3. Save the item, then call `attach_catalog_image` with `kind`, the item’s own `id` and `image_data` as a JPEG, PNG or WebP data URI. Activity, flight, hotel, room and transfer gallery photos can be up to **10 MiB** before base64 encoding. Core converts JPEG and PNG to 800-pixel-wide WebP at quality 75 and keeps existing WebP files unchanged. The gallery keeps its cover. Use the room ID for a room and the airline master ID for a flight photo. For country and location pictures, supply the [destination slot](../destination-setup.md) and follow its 5 MiB limit. Add-on icons are a separate field.
4. With `get_catalog_item`, match the returned `file_id` in `activity_photo_id`, `airline_photo_id`, `hotel_photo_id`, `room_images`, `transfer_photo_id` or the selected destination slot. Recheck the saved descriptions. Inspect the gallery after an uncertain upload. Repeating the same image bytes preserves a single entry.

## Remove or replace a gallery slide

1. Use `get_catalog_gallery` for the exact `kind` and `id` of an activity, flight (airline master), hotel, room or transfer. Match the slide to the user's selection using its one-based position and file details. Check the same master with `get_catalog_item` if you need to inspect media. A missing file ID alone does not establish that a slide is broken.
2. Follow [Approval gates](../approval-gates.md). Identify the exact slides, actions, replacement photos and any change to the cover or removal of the final slide. Get approval for those changes. Stop on ambiguous matches or missing permissions. The edit needs both `catalog.view` and `catalog.update`.
3. Call `edit_catalog_gallery` once per approved slide with the same `kind` and `id`, the current `gallery_version`, `position` and `confirmed: true`. For `action: "remove"`, omit `image_data`. For `action: "replace"`, send one original photo in `image_data` under the catalog limits above. This replaces a photo or video in place. It cannot upload a video.
4. Verify the returned slides and order. Within a master, work from the highest position down and use the latest returned version for each edit. After a conflict or timeout, read again, reconcile any completed edits and confirm any changed targets before proceeding. Report unresolved slides separately.

Never use `delete_catalog_item` for a slide. It acts on the whole master. Gallery edits leave stored files intact. Country and location pictures use [destination slots](../destination-setup.md).

## Public items and templates

Use `list_public_items` with `kind` and optional `query` to find public hotels, activities, flights, transfers, add-ons or proposal templates, including disabled ones. Use `transfer` for both transfer types and `template` for proposal templates. Follow `next_offset` until the exact match is clear.

Check `enabled` first. Use `set_public_item_access` with the same `kind`, the returned `id` and `enabled: true` to opt in. To revoke access for the workspace, follow [Approval gates](../approval-gates.md) and pass `enabled: false` and `confirmed: true`. Verify the resulting state with `list_public_items`. Discovery requires `catalog.view` and changes require `catalog.update`. This preserves the source item and every other workspace's access.

## Remove an item

Identify workspace, ownership, parent and affected children before applying [Approval Gates](../approval-gates.md). An owned hotel deletion removes rooms and their rates. A room deletion removes its rates. An activity deletion can remove images and contracts. For public items follow [Public items and templates](#public-items-and-templates). For a single rate use [Contracts](contracts.md). After an uncertain deletion, inspect the catalog before another attempt.
