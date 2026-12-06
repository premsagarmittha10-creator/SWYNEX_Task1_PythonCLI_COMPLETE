# SWYNEX Python CLI Application — Task Manager

A menu-driven command-line task manager developed using Python 3.

## Features
- Add a task with title, description, and priority
- View all tasks in a formatted table
- Update title, description, or priority
- Delete a task after confirmation
- Mark a task as completed
- Search by title or description (case-insensitive)
- Store tasks permanently in `tasks.json`
- Validate user input and handle file errors

## Requirements
- Python 3.8+
- No third-party packages

## Run the project
Open this folder in VS Code, open Terminal, and run:

```bash
python main.py
```

On Windows, if needed:

```bash
py main.py
```

## Project files
- `main.py`: menu and input/output
- `task_manager.py`: add, view, update, delete, complete, search logic
- `storage.py`: JSON file read/write
- `tasks.json`: saved task records

## Update behavior
When updating, press Enter to keep a field unchanged. Type `[CLEAR]` in the description field to clear the description.

## Manual verification
1. Add a task.
2. View all tasks.
3. Update the title or priority.
4. Search for a word from the task.
5. Mark it completed.
6. Delete it after confirmation.
7. Restart the app and verify that remaining tasks persist.
