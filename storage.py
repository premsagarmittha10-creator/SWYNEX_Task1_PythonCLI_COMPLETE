"""JSON file storage functions for the task manager."""

import json
from pathlib import Path

# The JSON file is always located beside this Python file.
DATA_FILE = Path(__file__).resolve().parent / "tasks.json"


def load_tasks():
    """Load tasks from JSON. A missing file means there are no tasks yet."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            "tasks.json is damaged or contains invalid JSON. "
            "Restore a valid backup before continuing."
        ) from error

    if not isinstance(data, list):
        raise ValueError("Invalid tasks.json format: expected a list.")
    return data


def save_tasks(tasks):
    """Write tasks to a temporary file and replace tasks.json."""
    temporary_file = DATA_FILE.with_name("tasks.tmp")
    try:
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
        temporary_file.replace(DATA_FILE)
    except OSError:
        try:
            if temporary_file.exists():
                temporary_file.unlink()
        except OSError:
            pass
        raise
