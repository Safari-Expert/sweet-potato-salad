# Workspace and Settings

Use the connected workspace ID and identify the person or setting before making a change. Check the [approval gates](approval-gates.md) for workspace, profile and access changes. To connect a client or review its grants, follow the [integrations guide](integrations.md).

| Settings area | MCP functions | How to use them |
| --- | --- | --- |
| Account | `get_workspace_settings`, `update_my_profile` | Read the signed-in profile. Send the approved changes to `first_name`, `last_name`, `phone`, `language` or `timezone_utc`. Use the CRM time-zone value. Read back the changed fields. |
| Brand Kit and workspace name | `get_my_tenant`, `preview_website_brand`, `update_my_tenant` | Read the current branding and use the website preview for a brand import. Apply the approved fields below. |
| Brand Kit → Agency References | `get_my_tenant`, `update_my_tenant`, `prepare_file_upload` | Find a saved agency contact by email or add an external agent with its own logo. |
| Enabled countries | `list_countries`, `search_global_countries`, `update_my_tenant` | Find each missing country by name or ISO code. Pass its ID in `add_country_ids` and verify the additions with `list_countries`. Existing countries are retained. Continue with the [destination guide](destination-setup.md) for places, descriptions and pictures. |
| Proposal defaults | `get_workspace_settings`, `get_proposal_creation_context` | The first reads base currency, quote currency and proposal margin. The second reads the defaults and options used to create a Draft. To change workspace defaults, open **Settings → Proposal**. For a single Draft see [Proposal](proposal.md) and [Themes](themes.md). |
| Proposal → Included & Excluded | `list_proposal_feature_sets`, `create_proposal_feature_set` | Inspect saved entries or create an approved named set. Follow [Included & Excluded sets](themes.md#included-and-excluded-sets) to select it on a new or existing Draft. |
| Subscription and members | `get_workspace_seats`, `list_workspace_members`, `invite_workspace_member`, `update_member_role` | Check capacity, identify a member, request an invitation or change a role as described below. |
| Integrations and message templates | `list_message_templates`, `get_message_template`, `render_message_template`, `create_message_template`, `update_message_template`, `delete_message_template` | The Email and WhatsApp cards provide access to saved message templates. Choose the channel and language, then follow [Message templates](communications/templates.md). Manage integration connections in the CRM. |

## Brand Kit

Read `get_my_tenant` for current branding and enabled countries. For a website import, call `preview_website_brand` with the business URL. Compare its name, logo candidates, colors, descriptions and social links with saved values. Leave missing preview values out. When the preview offers several suitable logos, let the user choose.

Call `update_my_tenant` with the approved `workspace_id`, `confirmed: true` and only the selected fields. Read the saved values back.

| Writable field | Value |
| --- | --- |
| `tenant_name` | Workspace display name. |
| `short_description`, `long_description` | Translation maps keyed by language. Omitted translations survive the update. |
| `long_logo_url` | HTTPS wide-logo asset selected from `cdn.brandfetch.io`. For a custom file upload, use the Brand Kit upload control. |
| `colors` | Complete replacement palette with type, six-digit hex color and brightness from 0 to 255 for each entry. |
| `social_links` | HTTPS links keyed by platform. Omitted platforms are preserved. |
| `supplier_address_line1` | First billing address line, when specifically included in the requested change. |
| `add_country_ids` | Global country IDs to enable. |

Use Brand Kit for workspace short-logo and avatar uploads.

## Agency References

For **Settings → Brand Kit → Agency References → Add agent**, read `agency_ref` from `get_my_tenant` when available. Match the complete email address, ignoring case and surrounding whitespace. Two contacts can share the same domain.

Prepare an `add_agency_reference` object with `agent_name`, `agent_email` and optional `agent_phone`. For a published business contact use its listed phone number. Confirm the workspace, exact contact and any logo before choosing one action.

- For a contact without a logo, call `update_my_tenant` with `workspace_id`, `confirmed: true` and `add_agency_reference`.
- To include a logo, use [one file transfer](catalog/file-uploads.md) with `purpose: "agency_logo"`, `workspace_id`, `confirmed: true` and `add_agency_reference`. Send the original PNG or SVG up to 1 MiB. The PUT creates the contact and its logo together. Skip the separate tenant update.

Verify the saved name, email, phone and uploaded logo's `file_id` by reading `agency_ref` again with `get_my_tenant`. After an uncertain response, look up the complete email before retrying. If the email already belongs to an entry with different details, review that entry in **Brand Kit → Agency References**.

## Subscription and members

1. Read `get_workspace_seats` for occupied, allowed and available seats. A null allowance means capacity is unknown. An allowance of eight seats with six occupied leaves two available. Seat purchases are handled in **Settings → Subscription**.
2. For an invitation, call `invite_workspace_member` with the approved workspace ID and exact email. Report the returned **invitation request received**. Verify joining separately with `list_workspace_members`.
3. For a role change, find the person with `list_workspace_members`. Follow `next_offset` when needed. Compare the current role with the requested access. Call `update_member_role` with the approved workspace ID, `user_id`, `user_role` and `confirmed: true`. The role IDs are 1 owner, 2 manager, 3 service agent, 4 booking agent and 5 restricted. Verify the saved role in the member list.

**Settings → Account** and **Settings → Subscription → Members** provide the corresponding CRM controls, subject to the signed-in user's permissions.
