
from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)

    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        raise IndexError("Invalid task index.")

    tasks[index]["completed"] = True

    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if not pending_tasks:
        print("No pending tasks.")
        return

    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"Task {index}:")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")
            print("Status: Pending")
            print("--------------------")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    progress = (completed_tasks / len(tasks)) * 100

    return progress
