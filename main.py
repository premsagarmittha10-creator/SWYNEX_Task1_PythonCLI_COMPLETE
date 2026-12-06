
from task_manager import (
    add_task,
    get_all_tasks,
    update_task,
    delete_task,
    mark_task_completed,
    find_tasks
)


def ask_task_id():
    while True:
        try:
            task_id = int(input("Enter task ID: "))
            if task_id > 0:
                return task_id
            print("Please enter a valid ID.")
        except ValueError:
            print("Enter numbers only.")


def print_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n" + "=" * 85)
    print(f"{'ID':<6}{'TITLE':<22}{'DESCRIPTION':<25}{'PRIORITY':<13}{'STATUS'}")
    print("-" * 85)

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(
            f"{task['id']:<6}"
            f"{task['title'][:20]:<22}"
            f"{task['description'][:23]:<25}"
            f"{task['priority']:<13}"
            f"{status}"
        )

    print("=" * 85)


def show_menu():
    print("\n========== TASK MANAGER ==========")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Search Task")
    print("0. Exit")
    print("==================================")


def pause():
    input("\nPress Enter to continue...")


def main():

    print("\nWelcome to Python Task Manager!")

    while True:

        show_menu()
        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                title = input("Enter task title: ").strip()

                if not title:
                    print("Task title cannot be empty.")
                    pause()
                    continue

                description = input("Enter description: ").strip()
                priority = input(
                    "Enter priority (Low/Medium/High): "
                ).strip()

                if not priority:
                    priority = "Medium"

                task = add_task(title, description, priority)

                print(f"\nTask added successfully! ID: {task['id']}")

            elif choice == "2":

                tasks = get_all_tasks()

                print("\nYOUR TASK LIST")
                print_tasks(tasks)

            elif choice == "3":

                tasks = get_all_tasks()
                print_tasks(tasks)

                if not tasks:
                    pause()
                    continue

                task_id = ask_task_id()

                existing = next(
                    (task for task in tasks if task["id"] == task_id),
                    None
                )

                if existing is None:
                    print("Task not found.")

                else:
                    print("\nEnter new details.")
                    print("Press Enter to keep the old value.")
                    print("Type CLEAR to remove the description.")

                    title = input(
                        f"Title [{existing['title']}]: "
                    ).strip()

                    description = input(
                        f"Description [{existing['description']}]: "
                    ).strip()

                    priority = input(
                        f"Priority [{existing['priority']}]: "
                    ).strip()

                    if description.upper() == "CLEAR":
                        description = ""
                    elif description == "":
                        description = None

                    updated = update_task(
                        task_id,
                        title=title if title else None,
                        description=description,
                        priority=priority if priority else None
                    )

                    if updated:
                        print("\nTask updated successfully!")
                    else:
                        print("\nTask could not be updated.")

            elif choice == "4":

                tasks = get_all_tasks()
                print_tasks(tasks)

                if not tasks:
                    pause()
                    continue

                task_id = ask_task_id()

                existing = next(
                    (task for task in tasks if task["id"] == task_id),
                    None
                )

                if existing is None:
                    print("Task not found.")

                else:
                    confirm = input(
                        f"Delete '{existing['title']}'? (y/n): "
                    ).strip().lower()

                    if confirm == "y":
                        if delete_task(task_id):
                            print("\nTask deleted successfully!")
                        else:
                            print("\nTask could not be deleted.")
                    else:
                        print("\nDelete cancelled.")

            elif choice == "5":

                tasks = get_all_tasks()
                print_tasks(tasks)

                if not tasks:
                    pause()
                    continue

                task_id = ask_task_id()

                if mark_task_completed(task_id):
                    print("\nTask marked as completed!")
                else:
                    print("\nTask not found.")

            elif choice == "6":

                keyword = input("Enter search keyword: ").strip()

                if not keyword:
                    print("Please enter a search keyword.")
                else:
                    results = find_tasks(keyword)
                    print("\nSEARCH RESULTS")
                    print_tasks(results)

            elif choice == "0":

                print("\nThank you for using Task Manager!")
                break

            else:
                print("\nInvalid choice. Select from 0 to 6.")

        except ValueError as error:
            print(f"\nError: {error}")

        except OSError as error:
            print(f"\nFile error: {error}")

        pause()


if __name__ == "__main__":
    main()
