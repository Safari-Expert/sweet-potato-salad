# Onboard a tour operator from a published itinerary

Use this workflow to onboard a new customer into their connected workspace and show them one of their own published trips in MeisterCRM. Match the operator and workspace first. The deliverable is a saved Draft for the intended lead, with the tour’s days in order and a verified zero or illustrative quotation. Follow [Approval gates](approval-gates.md) for workspace changes and replacements.

For the complete workflow, review the actions offered under **Settings → Integrations → MCP**. Brand review (`brand.view`) and saving approved settings (`workspace.manage_settings`) are separate grants. Destination discovery, registration, private detail initialization and images use `geography.view`, `geography.register`, `geography.initialize` and `geography.media`. Draft editing and new template creation use `proposals.edit_draft` and `proposals.create_template` alongside the appropriate lead, proposal and catalog grants. For a step unavailable through MCP, identify the missing action and give the operator the relevant CRM steps.

## Get the trip and map its days

1. Use the exact itinerary URL when supplied. If the operator gives only a homepage, follow a clearly matching named tour and check its title and duration. If several tours or departures fit, ask for the specific trip link. If the itinerary is inaccessible, accept its day-by-day text or brochure and identify any missing days.
2. Read the full itinerary, including expanded day sections. Make a working table with one row per day: day number, stop or route, overnight location, named accommodation, activities, transfers and included extras. Keep trip-wide inclusions once. Preserve free days, optional activities, border crossings and the final departure day. Count overnights separately from travel days.
3. Use the website for itinerary facts and the operator's own media. Record suitable photo sources alongside the matching day and service. Follow [Descriptions and pictures for new items](catalog/master-records.md#descriptions-and-pictures-for-new-items) when creating the catalog entries. Keep an unspecified hotel, flight time, supplier or inclusion clearly identifiable as unspecified. A price advertised on the website is a selling price and provides no evidence of a supplier rate.
4. Resolve the target lead, start date, traveler mix and currency from the request, the [lead](lead.md) and the [proposal defaults](proposal.md). For a new workspace, create a clearly labeled demo lead if requested or included in the onboarding task. Use a synthetic contact with a non-deliverable demo address for that lead and clarify missing trip choices together. Resolve all record IDs from the current workspace. Keep a real customer's lead and traveler roster tied to their own inquiry.

## Prepare the workspace and catalog

1. Check the [Brand Kit and enabled countries](workspace-and-settings.md). Review requested changes with the operator and follow [destination setup](destination-setup.md) for country and stop data. If the user declines branding, continue with the current brand. If a destination remains unavailable, identify the affected days and continue preparing the rest.
2. Match each service against the workspace catalog. Follow [Demo items and rates](catalog/demo-itinerary-items.md) for missing items and rates. Keep a short mapping from each day or global inclusion to its saved master ID, room or rate as applicable, and the intended location. Reuse these IDs when a service appears on several days or work resumes after an interruption.
3. Use zero as the default for a zero-price demo. If the user wants illustrative prices, record the currency, amount and basis (per person, per group, per room or per day) and label the result as a demo. If the choice affects the expected quotation and is unclear, resolve it before pricing.

## Build and save the Draft

1. Check the lead’s proposals for a matching Draft already created for this task. For a new website itinerary, use the [blank Draft procedure](proposal.md) with the actual title, arrival country, start date and day count. Use a template only if the operator selected it as the starting itinerary.
2. Follow [Build and calculate a Draft itinerary](itinerary.md) to turn the day table and catalog IDs into dated and global selections, save them against the Draft’s revision, and resolve pricing failures. Preserve the website’s free days, transfer endpoints and trip-wide inclusions.

## Verify and optionally create a template

Before handoff, reopen every itinerary country and location by its saved ID. Verify a saved hero, main and closing photo for each country and a place-specific main photo for each location, including reused records. Use the [destination guide](destination-setup.md) to fill missing slots. Complete the [saved-item check](catalog/master-records.md#descriptions-and-pictures-for-new-items) for every new catalog entry. If the task includes checking the customer-facing preview and the requested tools can display it, verify the photos there too. Otherwise report what was verified on the catalog records. Report any outstanding gap by record, slot and reason.

Reopen the saved proposal. Compare the lead, title, dates, day count, stop order, overnights, allocations, activities, transfers and global items against the day table. Check the saved customer total in the quote currency. Report a verified zero or the actual illustrative total. Link to the returned `editor_url` and name any unresolved settings.

If the operator wants a reusable itinerary, follow [Create a reusable proposal template](proposal.md#edit-verify-or-reuse-a-saved-proposal) using the verified Draft. On a new lead, check allocations and prices for its own party and dates.

If a required tool is unavailable, finish the supported work and give the signed-in CRM editor link, prepared day table, selected items and outstanding actions. Mark a blank or partially populated Draft **quotation pending** until the intended services and price are verified. In the editor, fill the dated timeline and **Global** items, save and check **Quotation**. The optional template action is **Templates → + Create Template**. Customer delivery requires a separate send request.
