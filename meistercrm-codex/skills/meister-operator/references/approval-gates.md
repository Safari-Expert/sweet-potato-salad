# Approval gates

Use this list to decide when to ask before calling an MCP write tool. For any other supported action, proceed on the user's in-scope request without a second approval. Resolve an ambiguous identity, target or required value before acting. A connection grant determines which actions the tool can perform.

## Actions requiring explicit approval

Identify the workspace, exact target and effect. For these actions, obtain the user's approval for the described change. An approval already given for that exact change or batch suffices. If the target or effect changes, ask about the revised action. Pass `confirmed: true` only where the tool requires it.

| MCP action | What the user approves |
| --- | --- |
| `create_proposal_feature_set` | Connected workspace, unique set name and exact Included and Excluded entries in each supplied language. For multiple sets, confirm the contents of each set. See [Included & Excluded sets](themes.md#included-and-excluded-sets). |
| `update_my_tenant` or `prepare_file_upload` with `purpose: "agency_logo"` | Current and proposed workspace brand fields, first billing address line, country additions or a new Agency Reference. For an agency addition, identify the contact and the phone and logo to save when supplied. Identify a workspace palette or wide-logo replacement explicitly. See [Workspace and Settings](workspace-and-settings.md). |
| `update_my_profile`, `update_member_role` | Connected workspace, person, current and proposed profile values or member role. Describe the resulting access for a role change. |
| `invite_workspace_member` | Workspace and exact invitation email. Check seats when available. The CRM may send an invitation. |
| `delete_lead` | Exact lead, name and ID. The CRM soft-deletes the lead and associated tasks and removes its document files. See [Leads](lead.md). |
| `update_lead`, `update_catalog_item` when removing saved travelers or fleet entries | Identify each existing traveler or vehicle the replacement array will remove. Edits and additions that retain the existing entries proceed on request. |
| `delete_catalog_item`, `delete_catalog_contract` | Owned master or rate, parent, affected children or files, and any gap in rate coverage. See [Catalog masters](catalog/master-records.md) and [Contracts](catalog/contracts.md). |
| `set_public_item_access` with `enabled: false` | Identify the public item or proposal template by kind, name and ID. Revocation removes access for the entire connected workspace and preserves the original item. Template revocation also requires the CRM permission to remove proposal templates. |
| `delete_message_template` | Template ID, name, channel and languages. Deletion removes the saved template and all translations. See [Message templates](communications/templates.md). |
| `commit_catalog_contract_import` | Validated file and preview, language, catalog type, target, additions and warnings. Review a new validation if file or target changes. See [Imports](catalog/import-export.md). |
| `attach_catalog_contract_pdf` or `prepare_file_upload` with `purpose: "contract_pdf"` | Exact original PDF and owned catalog master that will receive it. The PDF is appended to that master's rate sheets. |
| `edit_catalog_gallery` or `prepare_file_upload` with `purpose: "replace"` | The master, exact slides to remove or replace, replacement photos and any effect on the cover or final slide. |
| `set_draft_itinerary` on a populated Draft | Identify the Draft and latest revision, plus the dated and global items being retained or removed. Replacement recreates rows and loses row-specific text edits, manual prices and allocations. After approval pass `replace_existing: true`. See [Itinerary](itinerary.md). |
| `send_email`, `reply_email`, `send_whatsapp`, `reply_whatsapp` | Explicit instruction to send the identified content to the intended recipient or thread using the specified channel and account. See outbound messages below. |

A requested backward lead-stage change can return linked non-confirmed proposals to Draft. Explain the effect before the move and use the original lead-stage authorization. If a write times out, check the exact record or receipt before considering another call.

## Outbound messages

An explicit send or reply request covering recipient, channel and content authorizes that communication. For a read, summary, draft or preview, return that result. Ask only for missing or ambiguous sending instructions and required template values. Use one send or reply call per message. After an uncertain send, check the mailbox or chat first. Report what the channel confirms.

For more than **30 emails in one day** or **20 outgoing WhatsApp messages in one go**, explain the risk of spam complaints or filtering and suggest smaller groups. Count multiple planned WhatsApp messages to the same person. Use the user's stated plan, without collecting historical send totals. Confirm a change to the requested group or timing before applying it. See [Email](email.md) and [WhatsApp](whatsapp.md).
