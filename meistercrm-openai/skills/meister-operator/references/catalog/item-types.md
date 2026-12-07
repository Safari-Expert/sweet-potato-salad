# Catalog item types

Use `describe_catalog_type` with `kind` to discover writable fields for a master and its individual rates. Use `list_catalog_items` and `get_catalog_item` to identify the exact item and ownership. Match repeated names by parent, location or supplier.

| Kind | Master record | Contracts or related records |
| --- | --- | --- |
| `hotel` | Property descriptions, gallery, supplier, meal plans and property-wide pricing settings | Rooms belong to the property. |
| `room` | Room name, description, gallery and maximum occupancy | A room’s contracts hold its seasonal rates and meal-plan supplements. |
| `activity` | Activity location, duration, capacity, supplier and group/person basis | Rates depend on dates, ages and party size. |
| `transfer` | Service, capacity, supplier and fleet | Daily or taxi contracts specify prices and applicable routes. |
| `flight` | Airline, supplier and description | Contracts identify routes, schedules, frequency and fares. |
| `addon` | Features, group/person basis and day/global placement | Contracts hold the rates. |
| `supplier` | Supplier identity, contact and payment schedule | Use the item’s own supplier field to associate it with an existing supplier. |
| `location` | Workspace destination content and location pricing settings | Location contracts are individual entry, park or other fees. |
| `country` | Workspace’s header, main and ending descriptions and images | Resolve enabled countries and [destination details](../destination-setup.md) first. |

For a room capacity change use [master records](master-records.md), for a July rate use [contracts](contracts.md), and for a workbook or PDF use [contract files](import-export.md). For allocating two rooms on a particular Draft, use the [itinerary guide](../itinerary.md).
