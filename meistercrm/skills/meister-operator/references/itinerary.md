# Itinerary, calculation and allocation

| MCP function | Use |
| --- | --- |
| `get_proposal` | Read the saved Draft, revision, travelers, dated rows, global items and totals. |
| `list_catalog_items`, `get_catalog_item`, `list_catalog_contracts`, `get_catalog_contract` | Resolve catalog IDs, available rooms, contract dates and rate choices for the services. |
| `set_draft_itinerary` | Price and save the complete ordered set of catalog selections on an owned Draft. |

## Build and calculate a Draft itinerary

1. Read the saved proposal and check that the [lead](lead.md) has the intended travelers. Record the current revision and compare existing dated and global items with the requested plan.
2. Build the entire `items` array in itinerary order. Use `day` starting at 1 and an inclusive `end_day` for a multiday service. Preserve free days in the Draft duration. Reserve day 0 for a whole-trip `addon`. Supported types are `hotel`, `activity`, `taxi_transfer`, `standart_transfer` (API spelling), `flight`, `addon` and `location`.
3. Set `master_record_ids` to distinct positive catalog IDs per selection. For a hotel use room IDs and the chosen meal plan in `price_type`. For transfers, match the endpoints and contract type. Use contracted flights, and match the fee for a chargeable location. Omit `traveler_ids` for the whole party, or supply distinct participating travelers from this lead. Submit 1–1,000 selections with at most 100 IDs per selection and 1,000 dated selections after expanding IDs and service days.
4. Call `set_draft_itinerary` with `proposal_id`, the saved `revision` as `expected_revision`, and the complete plan. For a populated Draft, follow [Approval gates](approval-gates.md) before setting `replace_existing`. Replacement rebuilds every row with new identities and loses previous row edits, manual prices and allocations, including for services selected again. A retained voucher cancellation blocks replacement.
5. Read the saved proposal again. Compare dated and global items, participating travelers, service placement and the customer total in quote currency. On a conflict or uncertain save, reread before further changes. For a pricing rejection, use the reported item and date to check rates, room or vehicle, traveler ages, party size, location and currency. An empty Draft’s zero total cannot verify a priced itinerary.

## Recalculate, reallocate and preview party sizes

These are editor actions. Use the proposal’s `editor_url` for the requested operation.

| Intent | Where and how |
| --- | --- |
| Refresh prices on existing rows | Use the item’s **Recalculate** action or **Timeline actions → Recalculate** for the whole proposal. Review the working totals and save the desired result. Full-plan replacement would discard existing row-level work. |
| Rebuild traveler and room allocations | Use **Timeline actions → ReAllocate**. Review travelers, room allocations, catalog pricing and affected customizations before saving. |
| Explore alternate group sizes | Use **Proposal menu → Paximize** on a saved proposal. Select the adult party sizes, review prices and any excluded or unpriced services. Paximize previews scenarios without saving a new itinerary. |
