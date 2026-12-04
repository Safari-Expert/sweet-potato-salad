# Email and WhatsApp message templates

Templates belong to the signed-in user and have channel-specific permissions. In the CRM they are under **Settings → Integrations** on the Email or WhatsApp card.

| MCP tool | How to use it |
| --- | --- |
| `list_message_templates`, `get_message_template` | Select `type: "email"` or `"chat"` (WhatsApp). Resolve the template name within that channel, then inspect its ID and translations. |
| `render_message_template` | Supply type, template ID, language, and the lead ID or standalone recipient. For email replies set `reply: true` to retain the thread subject. |
| `create_message_template` | Supply the channel, name and a localized `message` map. Supply localized subjects for email. Verify the saved ID and translations. |
| `update_message_template` | Read the saved template first. Supply the saved `id`, `type` and changed fields. Each edited language map replaces that map, so send all translations to retain. |
| `delete_message_template` | Apply the [template deletion gate](../approval-gates.md) to the specific template and verify its removal from the channel list. |

## Fill missing values

Use the lead’s `contact.pref_language` or the recipient’s specified language. If unclear, ask. Check that the selected language has a body and, for new email using the template’s subject, a subject. If a translation is missing, offer an available template or a one-off draft in the desired language.

The supported lead fields are `{{contact.name}}`, `{{contact.surname}}`, `{{contact.mobile}}`, `{{contact.email}}` and `{{estimated_arrival_dt}}`. Read the preview’s `missing` values. Fill verified or user-provided details and ask for the remaining values together. Supply substitutions in `values` keyed by placeholder name without braces and render again. For a custom placeholder, clarify its meaning and substitute the confirmed value in the draft.

Check the final recipient, language, subject and body. Use the completed text only when a [send is authorized](../approval-gates.md). In the CRM, type `/` in the composer to select a template. [Email](../email.md) · [WhatsApp](../whatsapp.md)
