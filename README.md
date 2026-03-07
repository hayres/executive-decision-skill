# Executive Decision OpenClaw Skill

An OpenClaw skill to interact with the [Executive Decision](https://ed.zeriba.co.uk) task management platform.

## Features

- **List Tasks**: Fetch and display your current tasks in a clean terminal table.
- **Create Tasks**: Add new tasks with titles, descriptions, and priorities directly from OpenClaw.
- **Encrypted Data Support**: Automatically handles the AES-256-GCM decryption via the API layer.

## Installation

1. Clone this repository into your OpenClaw skills directory:
   ```bash
   git clone https://github.com/hayres/executive-decision-skill.git executive-decision
   ```
2. Ensure you have the `requests` library installed:
   ```bash
   pip install requests
   ```

## Configuration

Set the following environment variables in your shell or `~/.bashrc`:

```bash
export ED_EMAIL="your-email@example.com"
export ED_PASSWORD="your-secure-password"
export ED_API_URL="https://ed.zeriba.co.uk/api/v1" # Optional
```

## Usage

Once installed, OpenClaw can use this skill to:

- "Show me my tasks"
- "Add a task to complete the executive summary with priority 1"
- "What is on my to-do list for today?"

## Internal Scripts

- `scripts/list_tasks.py`: Authenticates and lists tasks.
- `scripts/create_task.py`: Authenticates and creates a new task.

## Security

This skill communicates over HTTPS with the Executive Decision API. Credentials should be stored in environment variables and never committed to version control.
