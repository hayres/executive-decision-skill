---
name: executive-decision
description: Fetch, create, update, and manage tasks from the Executive Decision API at ed.zeriba.co.uk. Use when the user asks to see their tasks, add new ones, or manage their to-do list.
---

# Executive Decision Task Management

This skill allows you to manage tasks on the Executive Decision platform.

## Configuration

The following environment variables must be set:
- `ED_API_URL`: The base URL of the API (default: `https://ed.zeriba.co.uk/api/v1`)
- `ED_EMAIL`: Your account email (e.g., `hayres@zeriba.co.uk`)
- `ED_PASSWORD`: Your account password

## Capabilities

### 1. List Tasks
Fetch and display all tasks for the authenticated user.

**Usage:**
```bash
python3 scripts/list_tasks.py
```

### 2. Create Task
Add a new task to your list.

**Usage:**
```bash
python3 scripts/create_task.py "Task Title" "Task Description" [priority]
```

### 3. Update/Delete Tasks
For more complex operations, you can use `curl` or modify the existing scripts.

**Endpoints:**
- `GET /tasks`: List all tasks
- `POST /tasks`: Create a task
- `GET /tasks/{id}`: Get task details
- `PUT /tasks/{id}`: Update task
- `DELETE /tasks/{id}`: Delete task

## Security

Task content is encrypted in the database but automatically decrypted by the API when fetched with a valid token. Ensure your `ED_PASSWORD` is kept secure and not logged.

---

**Developed for Enterprise Scale agility.**
