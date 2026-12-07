# Tasks

| Tool | How to use it |
| --- | --- |
| `list_tasks` | Select a `lead_id` or `agent_id`. With neither, the list defaults to the connected agent. Set `include_resolved: true` for closed tasks and pass `next_offset` as `offset` for the next page. |
| `get_task` | Read an active or resolved task by `task_id`. Match its lead, assignee, message and due date before editing. |
| `list_task_types` | Look up the workspace’s task-type IDs and labels. |
| `create_task` | Send the `lead_id`, `task_msg` and `task_due_date` including the time zone. Add an assignee, task type or priority if requested. |
| `update_task` | Send the `task_id` and changed fields. Use `clear_due_date: true` or `clear_task_type: true` to clear the respective field. Omit fields to retain them. |
| `resolve_task`, `reopen_task` | Send the `task_id` to mark an active task resolved or return a resolved task to Active. |

Check the saved lead, assignee and due time in the user’s time zone. Creates and updates may notify the assignee or sync a connected calendar. After an uncertain write, read the task or search the lead’s task list before retrying.

In the CRM, use **Tasks** or the [lead’s](lead.md#find-the-right-lead) task overview. **Add Task** creates a task. The card menu offers **Update** and **Resolve**. For a request to delete a standalone task, explain that the available action is **Resolve**, which retains the record, and let the user choose.
