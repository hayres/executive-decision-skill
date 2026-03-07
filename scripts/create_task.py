#!/usr/bin/env python3
import sys
import os
import requests
import json
from datetime import datetime, timedelta

API_BASE_URL = os.environ.get("ED_API_URL", "https://ed.zeriba.co.uk/api/v1")
EMAIL = os.environ.get("ED_EMAIL")
PASSWORD = os.environ.get("ED_PASSWORD")

def login():
    if not EMAIL or not PASSWORD:
        print("Error: ED_EMAIL and ED_PASSWORD environment variables must be set.")
        sys.exit(1)
    
    response = requests.post(f"{API_BASE_URL}/auth/login", json={
        "email": EMAIL,
        "password": PASSWORD
    })
    
    if response.status_code != 200:
        print(f"Login failed: {response.status_code} {response.text}")
        sys.exit(1)
    
    return response.json().get("token")

def create_task(token, title, description="", status="TODO", due_date=None, priority=5):
    headers = {"Authorization": f"Bearer {token}"}
    
    if not due_date:
        # Default to tomorrow
        due_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%dT12:00:00Z")

    payload = {
        "title": title,
        "description": description,
        "status": status,
        "dueDate": due_date,
        "priority": priority
    }
    
    response = requests.post(f"{API_BASE_URL}/tasks", headers=headers, json=payload)
    
    if response.status_code != 201:
        print(f"Failed to create task: {response.status_code} {response.text}")
        sys.exit(1)
    
    return response.json()

def main():
    if len(sys.argv) < 2:
        print("Usage: create_task.py <title> [description] [priority]")
        sys.exit(1)
    
    title = sys.argv[1]
    description = sys.argv[2] if len(sys.argv) > 2 else ""
    priority = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    
    token = login()
    task = create_task(token, title, description=description, priority=priority)
    
    print(f"Task created successfully with ID: {task.get('id')}")
    print(json.dumps(task, indent=2))

if __name__ == "__main__":
    main()
