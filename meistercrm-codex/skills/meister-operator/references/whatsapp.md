# Chat and WhatsApp

| Tool | How to use it |
| --- | --- |
| `list_whatsapp_chats` | List the signed-in user’s connected chats. Match the title and participants, including the group name when relevant. |
| `list_whatsapp_messages` | Read the selected `chat_id` in time order. Identify the intended incoming message when asked to reply to the latest message. |
| `reply_whatsapp` | Send to that existing `chat_id` with the final `body` and the [send authorization](approval-gates.md). |
| `send_whatsapp` | Start a conversation using the international phone number in `recipient`, the final body and send authorization. |

For a particular trip, match the [lead](lead.md) against the chat’s `leads[].lead_id`. A chat can have several linked leads or none. Use the lead’s verified mobile or a supplied standalone number for a new conversation. Resolve an ambiguous country calling code first.

For a personalized message, [render the chat template](communications/templates.md) and fill missing values. A summary or draft stays in the conversation with the user. For a send, follow the [outbound policy](approval-gates.md), issue one call and check the same chat if its outcome is uncertain. Report delivery or a read receipt only when the channel shows it.

The CRM equivalent is **Chat**. Connect the account in **Settings → Integrations → WhatsApp**.
