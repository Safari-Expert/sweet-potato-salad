# Proposals and reusable templates

| MCP function | Use |
| --- | --- |
| `list_proposals` | Find saved proposals across the workspace or for one `lead_id`. Follow `next_offset` when present. |
| `get_proposal` | Read a saved proposal by ID, including its status, dates, revision, travelers, itinerary, totals, settings and CRM editor link. |
| `get_proposal_creation_context` | Read the workspace defaults and selector values for the create drawer. |
| `list_proposal_templates` | Find reusable templates and their configuration. Filter by country or duration and match the name in the results. |
| `create_proposal` | Create a blank or template-based Draft on a lead. |
| `set_draft_itinerary` | Populate the timeline of an owned Draft. See [Itinerary](itinerary.md) for selections, pricing and replacement. |
| `create_proposal_template` | Save a new named reusable itinerary from a saved proposal and its exact revision. |

## Prepare a new Draft

1. Read the [lead](lead.md) for the contact, agent, destination, arrival date and trip length. Check the lead’s saved proposals for the requested trip. If using a template, match it by name and country. If a duration filter returns no matches, remove it and page through the results. Show the alternatives if the choice remains open. The template sets the Draft duration. Tell the user when it differs from their inquiry.
2. Read `get_proposal_creation_context` for the connected workspace. Build the inputs below, using the user’s explicit choices. For a tour operator’s published trip, follow [Website onboarding](website-itinerary.md).
3. Call `create_proposal` once. Read the returned ID with `get_proposal`, check the lead, Draft status, dates, settings and itinerary, and return the `editor_url`. After an uncertain create, check the lead’s proposals before retrying.

| Create input | How to fill it |
| --- | --- |
| Trip and lead | Supply `lead_id`, `proposal_name`, `arrival_country_id`, `trip_start_dt` as an ISO timestamp preserving the selected calendar date, and `duration_trip_days`. The create drawer sends `arrival_location_id: 1`. For a selected template, pass its `template_id` and `days` at creation. Use `allocation_options.max_room_capacity` when requested. |
| Currency and margin | Use `default_base_currency` for `proposal_currency` and the workspace `proposal_margin` fraction (0.15 for 15%). Resolve missing currency before creation. |
| Appearance | Build `config` from the default or the selected template. [Themes and presentation](themes.md) covers the section, feature and display fields. |
| Payment | In `payment_config` set `customer_name` and `customer_surname` from the lead contact, `currency` from `default_quote_currency` and `payment_url` from `default_payment_url` when set. Choose `default` from `account_details_ids` if present, otherwise the first returned ID, or `default` for an empty legacy list. Drawer defaults are an empty `payment_schedule`, zero `customer_vat` and `discount`, and false for `hide_price`, `white_label`, `display_breakdown` and `display_aci_price`. Customer VAT ranges from 0 to 1. A requested discount is a signed fraction from the workspace’s `default_discount` (at least −1) to zero. |

## Edit, verify or reuse a saved proposal

- For saved presentation and payment values, inspect `config` and `payment_config` returned by `get_proposal`. Report fields absent from that response as unverified. In the editor, **Timeline actions → Edit → Theme Configurations** or **Payment** shows the available controls. The payment account ID, payment URL, payment schedule and invoice visibility have no visible control in that drawer.
- To make a reusable template, read the saved `revision`, call `create_proposal_template` with `proposal_id`, `expected_revision` and the new `template_name`, then verify its name, country and day count with `list_proposal_templates`. After an uncertain write, check the list before retrying.
- Use the returned editor link for other menu actions, including editing an existing proposal’s settings, duplicating, confirming or unconfirming, publishing, viewing version history, vouchers or costs, and deleting. Availability depends on proposal status and access. Read the [itinerary guide](itinerary.md) for recalculation, reallocation and Paximize, and [themes](themes.md) for **Make Theme**.
