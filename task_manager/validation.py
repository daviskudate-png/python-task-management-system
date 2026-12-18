
from datetime import datetime


def validate_task_title(title):
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")
    return True


def validate_task_description(description):
    if not description or not description.strip():
        raise ValueError("Task description cannot be empty.")
    return True


def validate_due_date(due_date):
    try:
        if len(due_date) != 10:
            raise ValueError

        datetime.strptime(due_date, "%Y-%m-%d")

    except (ValueError, TypeError):
        raise ValueError(
            "Invalid due date. Please use YYYY-MM-DD format."
        )

    return True
