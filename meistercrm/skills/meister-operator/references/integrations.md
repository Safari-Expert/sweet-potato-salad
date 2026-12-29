# Integrations and MCP access

## Connect a client

1. Open **Settings → Integrations → MCP**, choose the client, and copy its setup prompt into that client. For manual setup, use the server address and client ID displayed on the card.
2. Sign in and review the client, account and workspace. **Restricted** starts with eligible lead, task, proposal and catalog reads. **Read only** includes all eligible reads, including email and WhatsApp history when available. **Full access** selects all eligible actions. Adjust individual actions or use **Clear all** to start with none. The choices depend on the client's requested actions and the user's role.
3. For an identity check, use `get_context` with no arguments when granted. Verify the user and workspace returned. For a settings-only connection, `get_workspace_settings` reads the workspace identity and signed-in profile when available.

## Select grants for a workflow

Inspect the tools advertised by the **current connection**. Reading email, sending email, reading WhatsApp, sending WhatsApp, managing templates and managing CRM records have separate grants. For example, replying to an existing conversation uses the read and send actions for that channel. Correspondence can already include linked leads. Add lead read access if the task requires a separate contact lookup. Add template view access to personalize a send with a saved template.

When an action is missing, check the client's requested permissions and the actions available to the user's role. Reconnect in the CRM to approve additional grants if available. The tool list may differ across connections and releases. Use the corresponding CRM workflow for actions outside that list.

Use **Settings → Integrations** to manage the underlying connections. For work inside an already-connected channel, see [Email](email.md), [WhatsApp](whatsapp.md) or [message templates](communications/templates.md).
