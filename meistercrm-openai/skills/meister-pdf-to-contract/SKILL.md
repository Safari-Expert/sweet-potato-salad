---
name: meister-pdf-to-contract
description: Convert supplier PDFs, spreadsheets and amendments into MeisterCRM contract CSVs, a two-sheet rate workbook and property-specific source PDFs. Use for hotels, activities, flights, transfers, location fees and add-ons, including source interpretation, pricing and file validation.
---

# Meister PDF to Contract

## Preparation and delivery

| Reference | What it covers |
| --- | --- |
| [Source documents to rate workbooks](references/general/source-etl.md) | Start here for the conversion workflow, source inventory, extraction, provenance and workbook delivery. |
| [Client folders](references/general/client-folder-operations.md) | Select and verify the customer’s destination, isolate working files and reuse existing deliverables. |
| [Rule ownership and precedence](references/general/rule-ownership.md) | Resolve conflicts among customer decisions, supplier terms, amendments and preparation rules. |
| [Location matching](references/location-reference/live-reference.md) | Verify workspace access and match places and transport endpoints, including ambiguous or missing references. |
| [Schema and validation](references/general/schema-and-validation.md) | Check template headers, field formats, record identity, date ranges and saved workbook values. |
| [Checking gates](references/general/checking-gates.md) | Reconcile source coverage, investigate exceptions and decide which rates are ready for delivery. |
| [Local preparation tools](references/local-tools.md) | Use the bundled helpers to build a property PDF and a two-sheet workbook, then stage the final file. |
| [Evidence, delivery and handoff](references/delivery.md) | Verify each lodge’s PDF and workbook, deliver the files and hand off a requested import to Meister Contract Operator. |

## Rate families

| Reference | What it covers | CSV template |
| --- | --- | --- |
| [Accommodation overview](references/hotels.md) | Buying rates, room shares, meal plans, country adjustments and booking limits. | |
| [Activities, transfers and flights overview](references/transport-activities.md) | Charging units, routes and schedules for transport and activities. | |
| [Location fees and add-ons overview](references/locations-addons.md) | Location fees and optional or compulsory extras by charging basis. | |
| [Hotel conversion](references/hotels/workflow.md) | Convert hotel, room and rate identities, seasons and supplements, then reconcile the workbook to the tariff. | [Hotel](assets/templates/hotel.csv) |
| [Activity conversion](references/activities/workflow.md) | Map charging models, age eligibility, capacity, duration and activity location. | [Activity](assets/templates/activity.csv) |
| [Transfer conversion](references/transfers/workflow.md) | Match transfer types, endpoints, direction, capacity and price bands. | [Transfer](assets/templates/transfer.csv) |
| [Flight conversion](references/flights/workflow.md) | Structure flight routes, schedules, fare validity, ages and availability. | [Flight](assets/templates/flight.csv) |
| [Location conversion](references/locations/workflow.md) | Map tariff distinctions, fee families, age bands and seasons to location rows. | [Location](assets/templates/location.csv) |
| [Add-on conversion](references/addons/workflow.md) | Determine placement, charge basis, grouping and feature fields for extras. | [Add-on](assets/templates/addon.csv) |

## Hotel preparation and review

| Reference | What it covers |
| --- | --- |
| [Source intake](references/hotels/source-intake.md) | Establish the requested scope, inventory each source and identify supported rates. |
| [Buying-rate evidence](references/hotels/commercial-and-signatures.md) | Select eligible supplier buying rates and retain the evidence linking each nightly tariff to its source. |
| [Dates and seasons](references/hotels/dates-and-seasons.md) | Resolve editions, operating calendars, holidays, closures and overlaps. |
| [Occupancy and ages](references/hotels/occupancy-and-ages.md) | Identify rooms, convert occupancy prices and verify fixed-room and missing-place supplements. |
| [Child policy](references/hotels/child-policy.md) | Derive age and admission bands, child-sharing rates and child-only quotes. |
| [Meal plans](references/hotels/meal-plans.md) | Determine the baseline board, increments, compulsory charges and child or holiday adjustments. |
| [Tanzania VAT and Tourism Development Levy](country/tanzania/vat-and-tdl.md) | Apply the mainland, Unguja and Pemba rules for inclusions, adjustments and rounding. |
| [Source and calendar tools](references/hotels/preparation-tools.md) | Run the hotel PDF inventory, extraction cache and inclusive date-interval helpers. |
| [Supplier collection review](references/hotels/source-review.md) | Pair sources and outputs across properties, review commercial coverage and verify findings independently. |

**Maintaining this index.** Link every file under `references/` here with a one-line description of its responsibility, including empty placeholders. Update the entry whenever you add, rename, move or change a reference. Keep tool lists and procedures in the owning reference.
