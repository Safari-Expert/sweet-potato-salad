# Chat and WhatsApp

| Tool | How to use it |
| --- | --- |
| `list_whatsapp_chats` | Use `unread_only` or a name `query` for headers. Follow `cursor` even on an empty filtered page. Check group versus direct and copy the selected row's `chat_cursor`, if present, into reads and replies. |
| `list_whatsapp_messages` | Read only the selected `chat_id`. Set `limit` to the number needed (default 20, maximum 100). Each page is chronological. Use the message `cursor` for earlier history. |
| `reply_whatsapp` | Send to that existing `chat_id` with the final `body` and the [send authorization](approval-gates.md). |
| `send_whatsapp` | Start a conversation using the international phone number in `recipient`, the final body and send authorization. |

For a particular trip, match the [lead](lead.md) against the chat’s `leads[].lead_id`. A chat can have several linked leads or none. Use the lead’s verified mobile or a supplied standalone number for a new conversation. Resolve an ambiguous country calling code first.

For a personalized message, [render the chat template](communications/templates.md) and fill missing values. A summary or draft stays in the conversation with the user. Verify the connected account, exact number or chat, whether it is a group and the final text under the [outbound policy](approval-gates.md). If the selected chat or account changes, stop and confirm again. Issue one call and check the same chat if its outcome is uncertain. Report delivery or a read receipt only when the channel shows it.

For a confirmation, match dates and destination before attributing a message to a trip. Report channel, time and a short excerpt. Explain missing access, incomplete pages or rate limits. A failed read cannot establish that nobody replied. Ask if a group sender or trip is ambiguous.

The CRM equivalent is **Chat**. Connect the account in **Settings → Integrations → WhatsApp**.
