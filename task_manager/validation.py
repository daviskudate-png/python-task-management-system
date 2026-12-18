
from datetime import datetime


def validate_task_title(title):
    if title is None or len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")
    return True


def validate_task_description(description):
    if description is None or len(description.strip()) == 0:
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
