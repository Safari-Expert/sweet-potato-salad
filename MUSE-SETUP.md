# MeisterCRM in Meta Muse

This guide is for **production**. Check that the server in MeisterCRM under
**Settings → Integrations → MCP** matches `https://app.meistercrm.com/mcp`.
If it differs, stop and open the guide from the correct environment.

## Connect your workspace

Ask Muse to connect to the MCP server above. Use the public client ID
`meistercrm-muse` only if Muse supports OAuth with S256 PKCE and the operator
has registered Muse’s exact callback for this environment. Set `resource` to
`https://app.meistercrm.com/mcp` and request only `leads.view` for the workspace check.
If sign-in is unavailable, report the issue and skip the workspace check.
You can still prepare the skills from GitHub.

Sign in on MeisterCRM’s own page, select your workspace and approve only the
access you need. Never paste passwords, API keys, tokens or sign-in links
into chat. To check the connection, ask Muse to call `get_context` and show
the workspace name. Stop if it differs from the one you selected. Disconnect
from the MCP settings in MeisterCRM to revoke access.

The initial `leads.view` grant is read-only. For another task, such as importing
supplier rates, reconnect with the actions you need and review those permissions
on the MeisterCRM consent page. Installing or updating skills never expands access.

## Load the three skills

Ask Muse to try the authenticated MCP Skills extension first. If the server
advertises `io.modelcontextprotocol/skills` and Muse supports it, use
`skills/list`, `skills/get` and `resources/read` to load each skill and its
supporting files. Check each skill using the table below.

| Skill folder | Open this file to check it |
| --- | --- |
| `meister-operator` | `references/approval-gates.md` |
| `meister-pdf-to-contract` | `assets/templates/hotel.csv` |
| `meister-contract-operator` | `scripts/hotel_rate_diff.py` |

### Install from GitHub

If remote skill discovery or loading is unavailable, ask Muse to use the
[shared skill folders](https://github.com/Safari-Expert/sweet-potato-salad/tree/production/meistercrm/skills)
on the `production` branch. Installing the files does not grant CRM access.

1. Resolve the branch to a single commit. Use only `meistercrm/skills/` at
   that revision. Ignore the other clients’ manifests and connection settings.
2. Show which folders would change and ask for approval. If Muse can save
   custom skills, copy each complete folder, keeping its `SKILL.md`, references,
   templates, helper scripts and original directory structure. Preserve local
   edits and unrelated files. Record the commit for future updates.
3. If Muse cannot save the skills, read the files for this conversation and
   report that limitation. Never promise that a later chat can use them.

## Check, update or repair

Ask Muse to read each `SKILL.md` and the matching file above, then report
the source and any missing files per skill. Repeat in a new chat to check
availability. During setup, keep CRM access read-only and leave scripts
unexecuted.

For an **update**, check remote skills again or compare the saved revision
with the current `production` branch. For a **repair**, identify missing or
changed files against the saved revision. Show the proposed changes, ask
before replacing any files and repeat the checks. Reconnect separately if
the workspace check fails.
