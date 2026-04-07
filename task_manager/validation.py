from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or title.strip() == "":
        raise ValueError("Title must be a non-empty string")
    return title.strip()


def validate_task_description(description):
    if not isinstance(description, str) or description.strip() == "":
        raise ValueError("Description must be a non-empty string")
    return description.strip()


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return due_date
    except ValueError:
        raise ValueError("Due date must be in format YYYY-MM-DD")