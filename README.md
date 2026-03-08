# Executive Decision (ED) Skill

## Overview
This skill integrates your OpenClaw agent with the **Executive Decision** task management platform. It allows the agent to fetch, create, and manage your tasks via the ED API.

## Features
- **List Tasks:** View all current tasks, filtered by status or priority.
- **Create Tasks:** Quickly add new items to your to-do list.
- **Status Updates:** Move tasks from 'TODO' to 'IN_PROGRESS' or 'DONE'.
- **Secure by Design:** All task content is encrypted on the server; only you (and your agent) can decrypt and read them.

## Configuration
The skill requires the following environment variables:
- `ED_API_URL`: The endpoint of your ED instance (e.g., `https://ed.zeriba.co.uk/api/v1`).
- `ED_EMAIL`: Your registered account email.
- `ED_PASSWORD`: Your account password.

## Usage
Once installed, your agent can handle requests like:
- "What's on my to-do list today?"
- "Add a high-priority task to check the server logs."
- "Mark the 'Review deck' task as done."

## Security Notice
This skill handles sensitive authentication credentials. Ensure your environment variables are stored securely and not exposed in public logs.
