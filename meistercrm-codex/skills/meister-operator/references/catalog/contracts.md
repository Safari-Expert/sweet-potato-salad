# Individual catalog contracts

| MCP tool | How to use it |
| --- | --- |
| `describe_catalog_type` | Read the writable rate fields for the parent kind. |
| `list_catalog_contracts`, `get_catalog_contract` | List by `kind` and `parent_id`. Add `contract_id` to read the exact rate. A room rate belongs to its room. |
| `create_catalog_contract`, `update_catalog_contract` | Send the parent and intended rate fields. For a change to an existing row include its ID and send only changed fields. |
| `delete_catalog_contract` | Identify the row, parent and resulting gap. Apply the [deletion gate](../approval-gates.md) before removing it. |

## Identify the rate

For a website itinerary with zero or illustrative pricing, follow [Demo items and rates](demo-itinerary-items.md) for the parent, placement and coverage to use for each service.

Confirm the [parent item](master-records.md), workspace or shared owner, currency and effective dates. Match the row's other conditions as well. An amount or a season name alone may match several rates.

For hotel rates, follow the [hotel contract review and pricing notes](master-records.md#hotel-contract-review-and-pricing-notes) guidance when an unanswered question blocks a rate or a known adjustment requires manual pricing.

| Rate | Check these terms |
| --- | --- |
| Room | Hotel and room, dates, ages, party-size band, base cost, single supplement, and half-board, full-board or all-inclusive supplement. Check the meal plans offered by the hotel. A meal-plan supplement of `0` is free. A `null` supplement is unavailable. |
| Activity | Activity, dates, minimum/maximum age, minimum/maximum party size and cost. Group pricing and capacity are activity settings. |
| Transfer | Transfer, daily or taxi service, dates, party-size band and cost. Match origin, destination and direction when applicable. |
| Flight | Airline, origin, destination, departure/arrival times, operating frequency, dates, age band and fare. Several fare rows can belong to one flight service. |
| Add-on | Add-on, dates, age band, party-size band and cost. Its master sets placement and group/person pricing. |
| Location or park fee | Location, fee description, dates, per-person or group basis and cost. New rates default to `min_pax: 1` and `max_pax: 999`. Supply positive bounds for a specific party-size band. Person fees can also specify age bands, overnight and camping amounts. Check the location's currency and group-capacity settings. |

## Change and verify

Check for exact matches, overlaps and ambiguous rows before writing. After saving, reread the affected rate and verify neighboring coverage. For a supplier-contract workflow, use `contract_workflow: true` on supported writes so the CRM records the connected application and update time on the owning master.

**Example.** If the user changes July's price and the existing season covers June through August, updating the whole row would change three months. Identify how to preserve June and August at their original terms without gaps or overlapping July rates. Retain age, party-size and supplement conditions. If the change requires deleting the old row, obtain approval for that effect. Verify coverage immediately before, during and after July. If the available tools cannot safely complete the split, direct the user to the Contracts tab.

For an unavailable half-board supplement, send `"fields": {"hb_supplement": null}`. For free half board, use `"fields": {"hb_supplement": 0}`. Omit `hb_supplement` when editing only the base cost.

To check a quoted price, open the item’s **Simulate** tab in MeisterCRM where available and enter the requested date and party. Reopening the rates verifies that the edit was saved. Simulation verifies the price for the chosen inputs.

[Back to the skill index](../../SKILL.md)
