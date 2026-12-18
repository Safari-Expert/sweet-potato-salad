# Itinerary, calculation and allocation

| MCP function | Use |
| --- | --- |
| `get_proposal` | Read the saved Draft, revision, travelers, dated rows, global items and totals. |
| `list_catalog_items`, `get_catalog_item`, `list_catalog_contracts`, `get_catalog_contract` | Resolve catalog IDs, available rooms, contract dates and rate choices for the services. |
| `set_draft_itinerary` | Price and save the complete ordered set of catalog selections on an owned Draft. |

## Customer visibility and optional items

Set these booleans independently on each `set_draft_itinerary.items` selection. They apply to each resulting row, including additional days and global add-ons. Read them back with `get_proposal` and carry forward the intended values when rebuilding a Draft.

| Field | Default | Effect |
| --- | --- | --- |
| `alternative` | `false` | Set to `true` for an optional item excluded from the base quote. |
| `invisible` | `false` | Set to `true` to hide the item from the customer itinerary. Its cost still contributes to the quote unless it is optional. |
| `map` | `true` | Set to `false` to omit the item from the customer map. A hidden item can still have a map pin. Optional items and standard transfers are excluded from the route even with `map: true`. |

For example, a fee included in the quote but hidden from both the itinerary and map uses `"alternative": false, "invisible": true, "map": false`.

## Build and calculate a Draft itinerary

1. Read the saved proposal and check that the [lead](lead.md) has the intended travelers. Record the current revision and compare existing dated and global items with the requested plan.
2. Build the entire `items` array in itinerary order. Use `day` starting at 1 and an inclusive `end_day` for a multiday service. Preserve free days in the Draft duration. Reserve day 0 for a whole-trip `addon`. Supported types are `hotel`, `activity`, `taxi_transfer`, `standart_transfer` (API spelling), `flight`, `addon` and `location`.
3. Set `master_record_ids` to distinct positive catalog IDs per selection. For a hotel use room IDs and the chosen meal plan in `price_type`. For a chargeable location match the fee. For transport follow [flight and transfer selections](#flight-and-transfer-selections). Omit `traveler_ids` for the whole party, or supply distinct participating travelers from this lead. Submit 1–1,000 selections with at most 100 IDs per selection and 1,000 dated selections after expanding IDs and service days.
4. Call `set_draft_itinerary` with `proposal_id`, the saved `revision` as `expected_revision`, and the complete plan. For a populated Draft, follow [Approval gates](approval-gates.md) before setting `replace_existing`. Replacement rebuilds every row with new identities and loses previous row edits, manual prices and allocations, including for services selected again. A retained voucher cancellation blocks replacement.
5. Read the saved proposal again. Compare dated and global items, participating travelers, service placement and the customer total in quote currency. Check the [destination card sequence](#destination-cards) and transport endpoints separately. On a conflict or uncertain save, reread before further changes. For a pricing rejection, use the reported item and date to check rates, room or vehicle, traveler ages, party size, location and currency. An empty Draft’s zero total cannot verify a priced itinerary.

### Destination cards

Use descriptive `location` cards for places the traveler will visit or stay in, such as a park, region, major city or town. Introduce the trip’s starting destination once and show each new destination after the transport that brings the traveler there. Airports and airstrips belong in the transport fields and service descriptions. Omit their standalone location cards.

Read across day boundaries. A traveler who wakes up in the same place is continuing the same visit, so leave the next morning’s repeated card out. Add a new card when the traveler returns after visiting another destination. For example, show Dar es Salaam on day 1 and again on day 5 after returning from Nyerere. On day 2 start with the airport transfer or flight, and on day 6 start with the departure transfer. A required location-fee reservation still follows its actual dates.

### One reservation across several days

For the same daily vehicle, room stay, dated add-on or location fee, send one selection in `set_draft_itinerary.items` with `day` and inclusive `end_day`. For example, a vehicle retained from day 1 through day 4 uses one `standart_transfer` selection with `day: 1, end_day: 4`. Three consecutive room nights use days 1–3 even when checkout is on day 4. Keep separate reservations, point-to-point taxis and day-zero global add-ons separate.

The calculator starts a new booking group for each selection. Sending four one-day selections in the same tool call creates separate reservations. Reopen the Draft and check the same nonempty `booking_id` on all expected dates for that service and allocation.

For a reservation with gaps, send the first service day in `day` and the later service days in `additional_days`, in increasing order. Omit `end_day`. For example, `day: 1, additional_days: [3, 5]` prices the same service on days 1, 3 and 5 under one booking ID. Check that days 2 and 4 have no row for that reservation. If the connected tool predates `additional_days`, use the CRM editor’s multiday selection for skipped dates.

### Flight and transfer selections

Resolve the actual endpoints in the workspace catalog, including airport and airstrip IDs when used. For a taxi or flight, the rate uses `src_location_id` and `dest_location_id`. The timeline selection uses `src_location_id` and `dst_location_id`. Verify the direction on the saved contract, including the return leg, and check the route on the map when accessible.

For `type: "flight"`, create the fare under the flight master and use the fare's positive `contract_group` in the timeline's `master_record_ids`. Read it back and match its route, departure/arrival times, operating day and date coverage. A zero-cost demo flight follows the same selection rules. If the necessary details are missing, use the [dated flight placeholder](catalog/demo-itinerary-items.md) and flag the outstanding details. A `self_book` flight cannot be saved through `set_draft_itinerary`.

## Recalculate, reallocate and preview party sizes

These are editor actions. Use the proposal’s `editor_url` for the requested operation.

| Intent | Where and how |
| --- | --- |
| Refresh prices on existing rows | Use the item’s **Recalculate** action or **Timeline actions → Recalculate** for the whole proposal. Review the working totals and save the desired result. Full-plan replacement would discard existing row-level work. |
| Rebuild traveler and room allocations | Use **Timeline actions → ReAllocate**. Review travelers, room allocations, catalog pricing and affected customizations before saving. |
| Explore alternate group sizes | Use **Proposal menu → Paximize** on a saved proposal. Select the adult party sizes, review prices and any excluded or unpriced services. Paximize previews scenarios without saving a new itinerary. |
