# Themes and proposal presentation

| MCP function | Use |
| --- | --- |
| `get_proposal_creation_context` | Read the workspace’s `default_theme` and available `feature_set_names`. |
| `list_proposal_feature_sets` | List saved names or inspect the localized entries for one exact name. |
| `create_proposal_feature_set` | Add one approved named set in **Settings → Proposal**. |
| `set_draft_feature_set` | Switch or hide the set on an owned Draft without changing the itinerary or prices. |
| `list_proposal_templates` | Inspect an existing template’s theme, sections and visibility. |
| `list_countries`, `list_locations` | Resolve country or location IDs in the connected workspace. |
| `create_proposal` | Apply an existing theme, destination content and Included & Excluded set during Draft creation. |
| `get_proposal` | Verify the saved `config` and obtain the editor link. |

## Included and Excluded sets

The workspace stores the entries. Proposals and templates refer to a set by name. Changing shared text can affect other proposals, including published ones. For a variation, create a new set and select it only on the requested Drafts. These entries describe the offer. Changing them does not add priced services or recalculate the quote.

1. Call `list_proposal_feature_sets` with `{}` for `workspace_id` and `feature_set_names`. This requires `proposals.view` or `workspace.manage_settings`. Pass an exact `set_name` to inspect its `included` and `excluded` entries. The result omits attached documents. Reuse an existing set if its contents match.
2. To add a set, follow [Approval gates](approval-gates.md). With `workspace.manage_settings`, call `create_proposal_feature_set` with the approved `workspace_id`, `confirmed: true`, a unique `set_name` up to 60 characters, and both ordered arrays. Names that differ only by case or surrounding spaces conflict. Supply up to 100 items per side. One side may be `[]`. Each entry has localized `name` and `description` maps. For example, an included transfer could be `{"name":{"en":"Airport transfer","es":"Traslado al aeropuerto"},"description":{"en":"On arrival","es":"A la llegada"}}`.
3. Read the set back by name and compare both lists. After a conflict or timeout, look up the saved name before another attempt. If the contents differ, leave the shared set intact and resolve the new name with the user.
4. For a new Draft, pass the saved name and visibility in `create_proposal` under `config.features`. For an existing Draft, use `get_proposal` to check the target, status, current selection and `revision`. With `proposals.view` and `proposals.edit_draft`, call `set_draft_feature_set` with `proposal_id`, the exact `expected_revision` and `set_name`. The selection is visible by default. Pass `hide: true` to hide it.
5. Verify `config.features.set_name`, `config.features.hide` and the saved revision with `get_proposal`. Check each requested Draft independently. After a conflict or uncertain result, read again and reconcile any intervening changes before retrying. If a set was created but assignment failed, report the saved set and the pending Draft separately.

## Configure a new proposal

1. For a blank Draft, start with `config.theme_id` from `default_theme`. For a template Draft, start with its saved configuration, including section visibility, a valid selected feature set even when hidden, and the printable setting. Apply requested overrides and use the drawer defaults for missing configuration.
2. Set each section’s ordered entries to objects with `id`, `type` (`country` or `location`) and `hide`. **Proposal Header** uses `sections.hero`, the destination **Discover Card** uses `sections.main`, and **Proposal Footer** uses `sections.ending`. Blank Drafts default each section to the arrival country with `hide: false`. Resolve the requested locations before substituting them.
3. Select an existing Included & Excluded set with `features.set_name` and `features.hide`. For a blank Draft with no explicit choice, use the first available name in the drawer’s alphabetical order. Skip legacy keys `true`, `false`, `included` and `excluded`. If no set exists, use an empty name and `hide: true`. Blank Drafts default `hide_invoice` and `hide_printable` to false.
4. Pass this `config` during [proposal creation](proposal.md), then read back the saved fields. Country and location text and images come from their [destination catalog records](destination-setup.md).

## Theme creation and later changes in the CRM

To create a visual theme, use **Proposal menu → Make Theme** on a generated proposal. For other visual changes to a saved proposal, use **Timeline actions → Edit → Theme Configurations**. To maintain the workspace’s default theme, open **Settings → Proposal**. For Brand Kit, see [Workspace and settings](workspace-and-settings.md).
