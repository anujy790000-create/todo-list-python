import json
import os

# File path for persistent storage
TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from JSON file"""
    global tasks
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, "r") as f:
                data = json.load(f)
                tasks = data if isinstance(data, list) else []
        except (json.JSONDecodeError, IOError):
            tasks = []
    else:
        tasks = []

def save_tasks():
    """Save tasks to JSON file"""
    try:
        with open(TASKS_FILE, "w") as f:
            json.dump(tasks, f, indent=2)
    except IOError:
        print("Error saving tasks to file.")

def add_task(task, priority="Normal"):
    tasks.append({"task": task, "status": False, "priority": priority})
    save_tasks()
    print(f"Task '{task}' added to the list with priority: {priority}.")

def remove_task(task):
    for t in tasks:
        if t["task"] == task:
            tasks.remove(t)
            save_tasks()
            print(f"Task '{task}' removed from the list.")
            return
    print(f"Task '{task}' not found in the list.")

def view_tasks():
    if tasks:
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, 1):
            status = "✓ Done" if t["status"] else "✗ Incomplete"
            priority = t.get("priority", "Normal")
            print(f"{i}. {t['task']} - Priority: {priority} - {status}")
    else:
        print("No tasks in the list.")

def update_task(old_task, new_task):
    for t in tasks:
        if t["task"] == old_task:
            t["task"] = new_task
            save_tasks()
            print(f"Task '{old_task}' updated to '{new_task}'.")
            return
    print(f"Task '{old_task}' not found in the list.")

def mark_task_done(task):
    for t in tasks:
        if t["task"] == task:
            t["status"] = True
            save_tasks()
            print(f"Task '{task}' marked as done.")
            return
    print(f"Task '{task}' not found in the list.")

def mark_task_incomplete(task):
    for t in tasks:
        if t["task"] == task:
            t["status"] = False
            save_tasks()
            print(f"Task '{task}' marked as incomplete.")
            return
    print(f"Task '{task}' not found in the list.")

def set_task_priority(task, priority):
    """Set priority (High, Normal, Low) for a task"""
    valid_priorities = ["High", "Normal", "Low"]
    if priority not in valid_priorities:
        print(f"Invalid priority. Please choose from: {', '.join(valid_priorities)}")
        return
    
    for t in tasks:
        if t["task"] == task:
            t["priority"] = priority
            save_tasks()
            print(f"Task '{task}' priority set to {priority}.")
            return
    print(f"Task '{task}' not found in the list.")

tasks = []
