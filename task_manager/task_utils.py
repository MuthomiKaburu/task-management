from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Global task list
tasks = []


def add_task(title, description, due_date):
    title = validate_task_title(title)
    description = validate_task_description(description)
    due_date = validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks_list=tasks):
    if index < 0 or index >= len(tasks_list):
        print("Invalid task index")
        return

    tasks_list[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks_list=tasks):
    pending = [t for t in tasks_list if not t["completed"]]

    if not pending:
        print("No pending tasks.")
        return

    for i, task in enumerate(pending):
        print(f"{i}. {task['title']} - Due: {task['due_date']}")


def calculate_progress(tasks_list=tasks):
    if len(tasks_list) == 0:
        return 0

    completed = sum(1 for t in tasks_list if t["completed"])
    progress = (completed / len(tasks_list)) * 100
    return progress