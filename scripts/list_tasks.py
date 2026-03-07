#!/usr/bin/env python3
import sys
import os
import requests
import json
from datetime import datetime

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

def list_tasks(token):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{API_BASE_URL}/tasks", headers=headers)
    
    if response.status_code != 200:
        print(f"Failed to fetch tasks: {response.status_code} {response.text}")
        sys.exit(1)
    
    return response.json()

def main():
    token = login()
    tasks = list_tasks(token)
    
    if not tasks:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Status':<12} {'Priority':<8} {'Due Date':<20} {'Title'}")
    print("-" * 80)
    for task in tasks:
        # Priority mapping
        prio = task.get("priority", 5)
        
        # Date formatting
        due = task.get("dueDate", "N/A")
        if due != "N/A":
            try:
                dt = datetime.fromisoformat(due.replace("Z", "+00:00"))
                due = dt.strftime("%Y-%m-%d %H:%M")
            except:
                pass
        
        title = task.get("title", "No Title")
        status = task.get("status", "UNKNOWN")
        
        print(f"{task.get('id', 'N/A'):<4} {status:<12} {prio:<8} {due:<20} {title}")

if __name__ == "__main__":
    main()
