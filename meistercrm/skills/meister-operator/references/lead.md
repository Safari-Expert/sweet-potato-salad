# Leads and travelers

## Find the right lead

| Tool | How to use it |
| --- | --- |
| `get_context`, `list_countries`, `list_locations` | Resolve this workspace’s stages and the trip’s country and location IDs. |
| `list_leads` | Search by contact name or email with `query` and narrow by `destination_country_id`. Defaults to the connected agent and active stages. Use `agent_id` and `stage_ids` to change those filters. Follow `next_offset` as `offset` when needed. |
| `get_lead` | Send `lead_id` for a compact trip summary. Tags and contact details are excluded by default. Request only the `sections` needed below. |
| `create_lead` | Match the inquiry to a direct customer or a saved agency representative. Send `fields` with one `contact`, trip details and either party counts or a traveler roster. Include at least one adult. The connected user becomes the initial assignee. |
| `update_lead` | Send `lead_id` and only the requested `changes`. Read the current record first. Nested contact edits merge with existing details. |
| `list_assignable_agents`, `assign_lead_agents` | Resolve active teammates, then submit the main agent and complete intended assignee roster. |
| `delete_lead` | After the [deletion approval](approval-gates.md), send the exact `lead_id` and `confirmed: true`. Verify the returned deletion result. |

| Section | Use it for |
| --- | --- |
| `trip` | Trip dates, destination, stage and ownership |
| `details` | Budget, announcement and representation status |
| `agency` | Representative name and email |
| `tags` | Shared lead labels |
| `email`, `phone` | A single contact method. Reserve `contact` for broader contact work. |
| `party` | Counts by age group at arrival |
| `roster` | Traveler names and IDs |
| `ages` | Traveler IDs and `age_at_arrival` |
| `roster_edit` | Names, IDs and `age_at_arrival` for roster edits |

Treat a missing age as unknown. Ages for placeholders created from party counts are estimates for pricing. Never present those estimates as verified ages. The traveler sections omit birth dates.

For totals, set `count_only: true` and use `total` and `counts_by_stage` with the workspace stage names. For arrivals use `date_field: "arrival"`. For new inquiries use `"created"`. Specify `from` (inclusive) and `before` (exclusive) as RFC 3339 timestamps using the user's timezone. State the range and agent. Match duplicate names by destination and travel dates before opening a record.

For follow-ups, start with the agent's open `list_tasks` results and match `lead_id` to lead summaries. Report the reason, due date, owner, next action and CRM link. A lead edit time cannot establish last contact or time in stage. Check correspondence or proposals only for relevant candidates when requested and permitted. Identify incomplete evidence.

## Match the agency representative before creating a lead

For every create request, compare the supplied email and full name with the connected workspace’s saved Agency References (`tenant.settings.agency_ref` in the CRM account data). Trim surrounding whitespace and compare `agent_email` and `agent_name` case-insensitively. Internal CRM assignees are a separate list.

| Match | Action |
| --- | --- |
| One exact full email match, or a name-only request with one exact full name match | Use the matched representative without another question. |
| Email domain only, conflicting name and email, or multiple plausible representatives | Ask once. For example, if the only link between an inquiry from `desk@marula.example` and Nora’s saved address `nora@marula.example` is the domain, ask “Is Nora representing the traveler on this trip?” If several entries fit, identify the intended one. A yes uses the selected entry. A no creates a direct lead. |
| No match and no other indication of an agency | Create a direct lead without asking about representation. Omit `represented` and `metadata.agent_ref`. |

For a represented lead, set `fields.represented` to the JSON boolean `true` and copy the **entire selected workspace entry** into `fields.metadata.agent_ref`, including `agent_name`, `agent_email`, `agent_phone` and the complete saved `agent_logo` and `agent_avatar` objects when present. Keep the inquiry’s contact details in `fields.contact`. Verify the saved lead’s representation and representative after creation with `get_lead` and `sections: ["details", "agency"]`.

Use `get_my_tenant` to look up contacts in `agency_ref` when the connection can read them. It returns contact details and the saved IDs and URLs for logos and avatars. If representation is requested or suspected and you need the full saved entry, obtain it from the same workspace or select it in the CRM Lead drawer before creating the lead. For an ordinary inquiry with no agency signal, proceed directly. Treat an unavailable list as an incomplete lookup.

## Build the traveler roster before creating a lead

Include at least one adult and at most 100 travelers. For a minors-only inquiry, clarify the accompanying adult before saving. Choose one input for the new lead.

- For counts alone, send `fields.traveler_counts` with whole numbers for `adults`, `children` and `infants`. If the party is unspecified, use one adult. The CRM creates placeholders and estimates dates for pricing.
- For individual travelers, send `fields.travelers`. Include `traveler_first_name`, `traveler_last_name` and `age` in whole years at arrival, for example `{"traveler_first_name":"Casey","traveler_last_name":"Example","age":32}`. If age is missing, ask for age at arrival or party counts. Never request or invent a birth date. Only when the user explicitly supplies a birth date for a new traveler may you send `traveler_dob` at midnight UTC in RFC 3339 format instead of `age`.

## Shared lead tags

Read `get_lead` with `sections: ["tags"]`. Everyone who can access that lead sees its labels. To add or remove a name, send the complete desired list in `update_lead`, for example `{"lead_id":41,"changes":{"metadata":{"tags":["VIP","Family trip"]}}}`. Keep other labels unless the user asks to remove them. Use `[]` to clear the list. Reuse an existing spelling when available. Tag names are case-insensitive.

Use `fields.metadata.tags` when creating a lead. Leave this field out of unrelated changes.

## Create or edit an inquiry

Use the contact’s name, email or mobile, destination country and estimated arrival. Default the contact language to `EN` when unknown. Include the requested trip length and per-person budget when supplied.

```json
{
  "fields": {
    "contact": {"name": "Casey", "surname": "Example", "email": "casey@example.invalid", "pref_language": "EN"},
    "destination_country_id": 17,
    "estimated_arrival_dt": "2028-06-12T00:00:00Z",
    "duration_trip_days": 5,
    "budget_per_person": 2400,
    "traveler_counts": {"adults": 1, "children": 0, "infants": 0}
  }
}
```

Resolve the destination ID in the connected workspace. An existing contact may be reused across leads. Check its identity before changing its details. Use the CRM for document uploads. A successful create or update returns a receipt with `lead_id`, `stage_id`, `updated_at` and `traveler_total`. Read just the relevant sections to verify other changes. After an uncertain create or update, search and read the record before retrying.

For a stage move, use the workspace stage ID in `changes.stage_id`. Moving backward across confirmation can return linked non-confirmed proposals to Draft. Explain that effect before moving the lead, then verify the stage. For assignee changes send `lead_id`, `main_agent_id` and all intended `assigned_agent` IDs including the main agent. A reassignment may notify members.

## Change the traveler roster

1. Read the latest `get_lead` with `sections: ["roster_edit"]`. An explicit `travelers: []` is empty. If the roster is missing or incomplete, retrieve it before editing.
2. Send the complete resulting array in `changes.travelers`. Include every retained `traveler_id` and only the fields being changed. For an unchanged person send just `{"traveler_id":42}`. The CRM preserves saved birth dates. Never copy back `age_at_arrival`, `age` or a birth date. Add new people using the individual traveler fields above and omit their IDs.
3. Omitted saved IDs are removed. Apply the [removal gate](approval-gates.md) before omitting anyone. Keep at least one adult and use the CRM for rosters exceeding 100. Roster changes can affect linked proposals. Verify retained and changed travelers after saving.

Use the connected CRM’s `/lead?lead_id={lead_id}` link for handoff. For correspondence, match the lead ID on the message or chat before using the channel. [Email](email.md) · [WhatsApp](whatsapp.md) · [Proposals](proposal.md)
