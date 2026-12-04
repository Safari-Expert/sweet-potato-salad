# Pipeline

| MCP function | Use in Pipeline |
| --- | --- |
| `get_context` | Read the connected workspace’s stage labels and IDs. |
| `list_leads` | Filter visible leads by `stage_ids` and optionally `agent_id` or a contact search. Narrow a truncated result. |
| `get_lead` | Verify the lead, current stage and assignees before a move. |
| `update_lead` | Set `changes.stage_id` to the workspace’s destination stage ID. |

For a requested move, identify the lead and stage, check the effect on linked proposals, apply the update once and read the saved lead back. The lead can disappear from the original stage filter after the move. See [Lead operations](lead.md) for roster, assignment and stage-change effects and [Approval gates](approval-gates.md) for actions requiring confirmation.
