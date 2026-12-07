# Themes and proposal presentation

| MCP function | Use |
| --- | --- |
| `get_proposal_creation_context` | Read the workspace’s `default_theme` and available `feature_set_names`. |
| `list_proposal_templates` | Inspect an existing template’s theme, sections and visibility. |
| `list_countries`, `list_locations` | Resolve country or location IDs in the connected workspace. |
| `create_proposal` | Apply an existing theme, destination content and Included & Excluded set during Draft creation. |
| `get_proposal` | Verify the saved `config` and obtain the editor link. |

## Configure a new proposal

1. For a blank Draft, start with `config.theme_id` from `default_theme`. For a template Draft, start with its saved configuration, including section visibility, a valid selected feature set even when hidden, and the printable setting. Apply requested overrides and use the drawer defaults for missing configuration.
2. Set each section’s ordered entries to objects with `id`, `type` (`country` or `location`) and `hide`. **Proposal Header** uses `sections.hero`, the destination **Discover Card** uses `sections.main`, and **Proposal Footer** uses `sections.ending`. Blank Drafts default each section to the arrival country with `hide: false`. Resolve the requested locations before substituting them.
3. Select an existing Included & Excluded set with `features.set_name` and `features.hide`. For a blank Draft with no explicit choice, use the first available name in the drawer’s alphabetical order. Skip legacy keys `true`, `false`, `included` and `excluded`. If no set exists, use an empty name and `hide: true`. Blank Drafts default `hide_invoice` and `hide_printable` to false.
4. Pass this `config` during [proposal creation](proposal.md), then read back the saved fields. Country and location text and images come from their [destination catalog records](destination-setup.md).

## Theme creation and later changes in the CRM

The MCP functions above apply existing settings when creating a Draft. To create a visual theme, use **Proposal menu → Make Theme** on a generated proposal. To change one saved proposal, open its editor and select **Timeline actions → Edit → Theme Configurations**. To maintain the workspace’s default theme or the content of Included & Excluded sets, open **Settings → Proposal**. For Brand Kit, see [Workspace and settings](workspace-and-settings.md).
