# MeisterCRM

Connect your MeisterCRM account to work with travel leads, tasks, proposals, and catalog records. Meister Operator guides you through the available CRM actions and approvals. Meister PDF to Contract converts supplier documents into reviewable rates. Meister Contract Operator checks those rates against your catalog, imports approved changes and verifies the saved result.

## Connect your workspace

After installation, connect MeisterCRM, sign in and review the workspace and account. **Restricted** starts with eligible reads for leads, tasks, proposals and the catalog. **Read only** includes all eligible reads, including email and WhatsApp history when available. **Full access** selects all eligible actions, including sending when available. You can adjust individual permissions before approving.

Ask which workspace is connected or how many leads arrive next month. If an action is missing, check the permissions on this connection and your CRM role. For mail or chat, check the channel in **Settings → Integrations**. Manage or disconnect individual connections in **Settings → Integrations → MCP**. Reconnect to grant different permissions. Disconnecting leaves earlier conversations in your AI client.

## Data and files

The client sends tool arguments to MeisterCRM and receives permitted results. Your AI provider can process the records you request. Review the sending account, channel, recipient and final message before approving delivery. Use party counts or ages at arrival for travelers. Keep identity documents, payment details, passwords and verification codes out of messages and uploads.

The contract skills include optional local Python helpers for extraction, comparisons and validation. PDF extraction uses `pypdf`. Choose an authorized source folder and a separate, private, unsynced folder for cached text, reports and workbooks. Remove local working files when finished. Only stage supplier rate files approved for transfer to MeisterCRM. Staging lasts 30 minutes. Confirmed imports save rates and confirmed attachments store the original PDF with the selected catalog record. File names and message text have targeted safeguards. Document contents can still contain private information.

[Setup guide](https://www.meistercrm.com/en/mcp) · [Support](mailto:info@meistercrm.com) · [Privacy](https://www.meistercrm.com/en/privacy) · [Terms](https://www.meistercrm.com/en/terms)
