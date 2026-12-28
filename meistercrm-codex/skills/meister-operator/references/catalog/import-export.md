# Catalog contract files, import and export

Use the file actions below for one existing workspace-owned catalog master. Distinguish importing rate rows, attaching an original PDF under **Documents**, and exporting existing records.

For a supplier onboarding or contract review, use **Meister PDF to Contract** to prepare a workbook from source documents. Use **Meister Contract Operator** to reconcile, import or amend the reviewed rates and verify the saved catalog records.

| MCP tool | How to use it |
| --- | --- |
| `prepare_file_upload` | For a [local file](file-uploads.md), use `contract_stage` to stage a workbook up to 8 MiB or a PDF up to 5 MiB. Keep the staged `file_id` for up to 30 minutes on the same connection. Use `contract_pdf` to attach an [approved](../approval-gates.md) PDF directly to its master. Verify each PUT receipt before continuing. |
| `validate_catalog_contract_import` | Supply the staged workbook’s `file_id`, owner `kind`, master `id` and `language`. The importer previews the first worksheet. For a hotel, target the hotel ID with its existing rooms. |
| `commit_catalog_contract_import` | Review the ready preview with the user under [Approval Gates](../approval-gates.md). Send the approved `validation_id` and `confirmed: true`. Reusing that ID retrieves the receipt. |
| `attach_catalog_contract_pdf` | Check the current attachments. After [approval](../approval-gates.md), pass the original staged PDF’s `file_id`, owner `kind`, master `id` and `confirmed: true`. Verify the attachment on the identified master. |

Stage only the approved supplier workbook or rate sheet. Check the filename and contents for identity documents, card details, credentials and unrelated customer records before upload. A successful upload does not certify that the document is safe. If in doubt, ask for a clean supplier file. Preserve the approved original bytes when attaching a PDF.

## Check the rates

| Master kind | Check the file against the master |
| --- | --- |
| `hotel` | Property, rooms and capacity, seasons and supplements. Resolve missing rooms first. |
| `activity` | Location, duration, currency and price bands. |
| `transfer` | Vehicle capacity, daily or taxi service, routes and costs. |
| `flight` | Airline, route direction, schedule, frequency and fares. |
| `addon` | Placement, features and per-person or group pricing basis. |
| `location` | Fee name, dates, currency, group or person basis and overnight or camping cost. |

Review proposed additions, held or duplicate rows and warnings. Resolve a blocked preview before committing. A new file, language or target requires fresh validation and review. Use the existing [contract row](contracts.md) for a correction to a known rate. After commit, verify saved dates, amounts and parent items. For a partial or unknown result, retrieve the receipt and reconcile saved rows before retrying any missing work.

## CRM controls

Use **Catalog → Import** for a CSV, a multi-item import or a file that creates masters and children. For one existing master select **Import** in its drawer. Keep template headers, review the validation report and accept only the reviewed file and scope. For any newly created catalog items, finish the [content and picture checks](master-records.md#descriptions-and-pictures-for-new-items).

To export one item, use **Export** in its drawer. For all rooms/rates of a property export the hotel. To export a catalog view, set type, filters and ownership scope before **Export All**, which uses the filtered results. The Countries tab has no file action. Verify the download format and item coverage.
