"""Task management operations used by the command-line application."""

from datetime import datetime
from storage import load_tasks, save_tasks

ALLOWED_PRIORITIES = {"Low", "Medium", "High"}


def _get_next_id(tasks):
    """Generate a unique positive ID based on saved tasks."""
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(title, description="", priority="Medium"):
    """Validate and save a new task. Return the created task dictionary."""
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")

    priority = priority.strip().capitalize()
    if priority not in ALLOWED_PRIORITIES:
        raise ValueError("Priority must be Low, Medium, or High.")

    tasks = load_tasks()
    task = {
        "id": _get_next_id(tasks),
        "title": title,
        "description": description.strip(),
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def get_all_tasks():
    """Return every saved task."""
    return load_tasks()


def update_task(task_id, title=None, description=None, priority=None):
    """
    Update a task.
    None means leave the existing field unchanged.
    An empty string for description clears the description.
    """
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            if title is not None:
                title = title.strip()
                if not title:
                    raise ValueError("Task title cannot be empty.")
                task["title"] = title

            if description is not None:
                task["description"] = description.strip()

            if priority is not None:
                priority = priority.strip().capitalize()
                if priority not in ALLOWED_PRIORITIES:
                    raise ValueError("Priority must be Low, Medium, or High.")
                task["priority"] = priority

            save_tasks(tasks)
            return True
    return False


def delete_task(task_id):
    """Delete the task with the given ID. Return True when deleted."""
    tasks = load_tasks()
    remaining_tasks = [task for task in tasks if task["id"] != task_id]
    if len(remaining_tasks) == len(tasks):
        return False
    save_tasks(remaining_tasks)
    return True


def mark_task_completed(task_id):
    """Set the completed status to True. Return False if ID is missing."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return True
    return False


def find_tasks(keyword):
    """Return tasks matching keyword in title or description."""
    keyword = keyword.strip().casefold()
    if not keyword:
        raise ValueError("Search keyword cannot be empty.")

    return [
        task for task in load_tasks()
        if keyword in task["title"].casefold()
        or keyword in task["description"].casefold()
    ]
