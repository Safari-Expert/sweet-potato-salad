# Leads and travelers

## Find the right lead

| Tool | How to use it |
| --- | --- |
| `get_context`, `list_countries`, `list_locations` | Resolve this workspace’s stages and the trip’s country and location IDs. |
| `list_leads` | Search by contact name or email with `query`. The default view uses the connected agent and active stages. Use `agent_id` and `stage_ids` to change those filters. Narrow the search when `truncated` is true (100-result cap). Use the CRM for date filters. |
| `get_lead` | Read a specific `lead_id`, contact, agents and full traveler roster. Resolve duplicate names using the minimum identifying details. |
| `create_lead` | Match the inquiry to a direct customer or a saved agency representative. Send `fields` with one `contact`, trip details and a traveler roster containing at least one adult. The connected user becomes the initial assignee. |
| `update_lead` | Send `lead_id` and only the requested `changes`. Read the current record first. Nested contact edits merge with existing details. |
| `list_assignable_agents`, `assign_lead_agents` | Resolve active teammates, then submit the main agent and complete intended assignee roster. |
| `delete_lead` | After the [deletion approval](approval-gates.md), send the exact `lead_id` and `confirmed: true`. Verify the returned deletion result. |

## Match the agency representative before creating a lead

For every create request, compare the supplied email and full name with the connected workspace’s saved Agency References (`tenant.settings.agency_ref` in the CRM account data). Trim surrounding whitespace and compare `agent_email` and `agent_name` case-insensitively. Internal CRM assignees are a separate list.

| Match | Action |
| --- | --- |
| One exact full email match, or a name-only request with one exact full name match | Use the matched representative without another question. |
| Email domain only, conflicting name and email, or multiple plausible representatives | Ask once. For example, if the only link between an inquiry from `desk@marula.example` and Nora’s saved address `nora@marula.example` is the domain, ask “Is Nora representing the traveler on this trip?” If several entries fit, identify the intended one. A yes uses the selected entry. A no creates a direct lead. |
| No match and no other indication of an agency | Create a direct lead without asking about representation. Omit `represented` and `metadata.agent_ref`. |

For a represented lead, set `fields.represented` to the JSON boolean `true` and copy the **entire selected workspace entry** into `fields.metadata.agent_ref`, including `agent_name`, `agent_email`, `agent_phone` and the complete saved `agent_logo` and `agent_avatar` objects when present. Keep the inquiry’s contact details in `fields.contact`. Verify the saved lead’s representation and representative after creation.

Use `get_my_tenant` to look up contacts in `agency_ref` when the connection can read them. It returns contact details and the saved IDs and URLs for logos and avatars. If representation is requested or suspected and you need the full saved entry, obtain it from the same workspace or select it in the CRM Lead drawer before creating the lead. For an ordinary inquiry with no agency signal, proceed directly. Treat an unavailable list as an incomplete lookup.

## Build the traveler roster before creating a lead

1. Include at least one adult. For an unspecified party, create one placeholder named `Adult 1` with an empty surname. Honor supplied traveler names, dates of birth and party counts. If the user explicitly describes a minors-only party, clarify the accompanying adult before saving.
2. Read the workspace age bands from `tenant.settings.age_settings` when available. With `{"child":2,"adult":12}`, ages below 2 are infants, ages 2 through 12 inclusive are children, and ages above 12 are adults. Current MCP workspace reads omit these thresholds. For a child or infant placeholder, use the workspace’s confirmed thresholds from Settings or the user.
3. Keep a supplied birth date. For a placeholder, calculate the reference date as the estimated arrival date plus the trip duration in calendar days **plus one day**. Use zero days in this calculation if duration is unspecified. From that date subtract **23 calendar years for an adult**, the workspace’s `adult` threshold in years for a child, or its `child` threshold in years for an infant. Check the intended age band throughout the trip, including leap-day cases. Number placeholders within each group (`Adult 1`, `Child 1`, `Infant 1`). These are estimated birth dates for pricing.
4. Send every DOB as a valid RFC 3339 timestamp at midnight UTC. Never send a missing or year-one date. Omit `traveler_id` for a new traveler and set the deprecated `traveler_passport_id`, `traveler_passport_exp_dt` and `traveler_passport_issue_dt` fields to JSON `null`.

## Create or edit an inquiry

Use the contact’s name, email or mobile, destination country and estimated arrival. Default the contact language to `EN` when unknown. Include the requested trip length and per-person budget when supplied. In this direct-lead example, arrival on June 12, 2028 plus five days plus one gives June 18, 2028. The default adult turns 23 on that date.

```json
{
  "fields": {
    "contact": {"name": "Casey", "surname": "Example", "email": "casey@example.invalid", "pref_language": "EN"},
    "destination_country_id": 17,
    "estimated_arrival_dt": "2028-06-12T00:00:00Z",
    "duration_trip_days": 5,
    "budget_per_person": 2400,
    "travelers": [{
      "traveler_first_name": "Adult 1",
      "traveler_last_name": "",
      "traveler_dob": "2005-06-18T00:00:00Z",
      "traveler_passport_id": null,
      "traveler_passport_exp_dt": null,
      "traveler_passport_issue_dt": null
    }]
  }
}
```

Resolve the destination ID in the connected workspace. An existing contact may be reused across leads. Check its identity before changing its details. Use the CRM for document uploads. After an uncertain create or update, search and read the record before retrying.

For a stage move, use the workspace stage ID in `changes.stage_id`. Moving backward across confirmation can return linked non-confirmed proposals to Draft. Explain that effect before moving the lead, then verify the stage. For assignee changes send `lead_id`, `main_agent_id` and all intended `assigned_agent` IDs including the main agent. A reassignment may notify members.

## Change the traveler roster

Read the latest `get_lead`. An explicit `travelers: []` is empty. If the roster is missing or incomplete, retrieve it before editing. Copy every retained traveler’s ID and writable fields. For additions, use the same DOB and passport rules as on create and omit the new traveler’s ID. Send the full resulting array in `changes.travelers` with at least one adult. Omitted saved IDs are removed, so apply the [removal gate](approval-gates.md) before omitting anyone. Use the CRM for rosters exceeding 100. Verify retained and changed travelers after saving. Roster changes can affect linked proposals.

Use the connected CRM’s `/lead?lead_id={lead_id}` link for handoff. For correspondence, match the lead ID on the message or chat before using the channel. [Email](email.md) · [WhatsApp](whatsapp.md) · [Proposals](proposal.md)
