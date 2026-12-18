# Countries and locations

To enable an itinerary country or change workspace branding, use [Workspace and Settings](workspace-and-settings.md). Use this guide for the country's catalog detail and the places on its itinerary.

| MCP functions | Use |
| --- | --- |
| `list_countries`, `search_global_countries`, `list_locations` | Read workspace destinations and look up a missing country's global reference ID. |
| `search_location_candidates`, `register_global_location` | Match a place by name and country, then register the verified candidate. |
| `get_catalog_item`, `initialize_destination_detail`, `update_catalog_item` | Read, initialize and edit the workspace's country or location detail. |
| `attach_destination_image`, `attach_catalog_image` | Save an image in a specific country or location slot. Both use the geography media grant and the same slot names and upload limits. |

Follow the [original photo and transfer failure guidance](catalog/master-records.md#descriptions-and-pictures-for-new-items). Country and location photos have a separate limit of 5 MiB decoded and 32 million pixels.

## Describe each itinerary country

1. Match the destination to an enabled country in `list_countries`. For a missing country, use the country-addition workflow in [Workspace and Settings](workspace-and-settings.md). Country enablement applies to the master-data workspace as well. Catalog copying requires distinct source and target workspaces.
2. Read the country with `get_catalog_item`. If workspace detail is missing, call `initialize_destination_detail` with `kind: "country"` and the reference ID. Use `update_catalog_item` for opening (`proposal_desc`), main (`main_desc`) and closing (`ending_desc`) descriptions. For website onboarding, write English and the destination language. In multilingual destinations, use the tour language or resolve the operator's preference. Preserve existing translations and follow the [description length check](catalog/master-records.md#descriptions-and-pictures-for-new-items).
3. For onboarding, fill the `hero`, `main_pictures` and `ending` slots with three distinct, representative photos. Retain suitable saved pictures. Prefer sources from the operator's itinerary, then reusable photos of that country with any required attribution.
4. Call `attach_catalog_image` or `attach_destination_image` with `kind: "country"`, the country reference ID and the exact slot. Supply one JPEG, PNG or WebP as an `image_data` data URI, up to 5 MiB decoded. The new image leads the slot and earlier photos remain. Read the country again with `get_catalog_item` and verify the returned `file_id` in that slot.

## Register and describe major stops

1. Compare overnights, major visits and transport endpoints with `list_locations`. Match name, country, aliases and place type. Register significant stops such as a village, town, city, park or region that the traveler visits. An airport and its city are separate references. Resolve or register airports and airstrips for flight and transfer endpoints and follow the [destination card rules](itinerary.md#destination-cards) for the visible itinerary. Keep incidental places in the narrative.
2. For a missing place, call `search_location_candidates` with the place and country. Check the provider category, country and coordinates before registering. Accept a matching populated place, airport, airstrip or region. Reject accommodation and other business or POI results even when the name matches. Hotels, lodges and camps belong in the hotel catalog under their geographic stop. For a transfer to a lodge, use its town or park as the route endpoint and name the property in the transfer description. If the search returns only a property, search for the underlying place. Resolve ambiguous matches with the operator. Call `register_global_location` with the selected `place_id` and expected `country_id`. This adds shared geography and prepares private workspace detail. Refresh `list_locations` and use the CRM location ID.
3. For destinations shown on cards, use `get_catalog_item` to check their content and `initialize_destination_detail` with `kind: "location"` if detail is missing. For onboarding, fill missing `main_desc` translations in English and the trip language. To add a place-specific image, call either uploader with `kind: "location"`, the location reference ID and `slot: "main_pictures"`. The same three slots and 5 MiB limit apply. Prefer the operator's trip photos and retain attribution for licensed alternatives. Read back each displayed destination's saved description and file ID. Verify transit-only endpoints by ID and direction on the saved transport.
