import sys

import requests

from api_client import Task, fetch_task, fetch_tasks


def display_tasks(tasks: list[Task]) -> None:
    if not tasks:
        print("No tasks available.")
        return

    title_width = max(
        len("TITLE"),
        max((len(task.title) for task in tasks), default=0),
    )
    print(f"{'ID':>3}  {'TITLE':<{title_width}}  STATUS")
    print(f"{'-' * 3}  {'-' * title_width}  {'-' * 9}")
    for task in tasks:
        status = "Completed" if task.completed else "Not completed"
        print(f"{task.id:>3}  {task.title:<{title_width}}  {status}")


def search_tasks(tasks: list[Task], query: str) -> list[Task]:
    normalized_query = query.strip().lower()
    if not normalized_query:
        return []

    return [
        task
        for task in tasks
        if normalized_query in task.title.lower()
    ]


def view_all_tasks() -> None:
    try:
        tasks = fetch_tasks()
    except (requests.RequestException, ValueError) as error:
        print(f"Unable to retrieve tasks: {error}", file=sys.stderr)
        return

    display_tasks(tasks)


def view_task_by_id() -> None:
    raw_task_id = input("Enter a task ID: ").strip()
    try:
        task_id = int(raw_task_id)
    except ValueError:
        print("Please enter a valid numeric task ID.", file=sys.stderr)
        return

    if task_id <= 0:
        print("Please enter a positive task ID.", file=sys.stderr)
        return

    try:
        task = fetch_task(task_id)
    except (requests.RequestException, ValueError) as error:
        print(f"Unable to retrieve task: {error}", file=sys.stderr)
        return

    if task is None:
        print(f"No task found with ID {task_id}. Please check the ID and try again.")
        return

    display_tasks([task])


def search_tasks_by_title() -> None:
    query = input("Enter a title to search for: ").strip()
    if not query:
        print("Please enter a search term.", file=sys.stderr)
        return

    try:
        tasks = fetch_tasks()
    except (requests.RequestException, ValueError) as error:
        print(f"Unable to retrieve tasks: {error}", file=sys.stderr)
        return

    matches = search_tasks(tasks, query)
    if not matches:
        print(f"No tasks found matching \"{query}\".")
        return

    display_tasks(matches)


def main() -> int:
    while True:
        print("\nTask Viewer")
        print("1. View all tasks")
        print("2. Retrieve one task by ID")
        print("3. Search tasks by title")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            view_all_tasks()
        elif choice == "2":
            view_task_by_id()
        elif choice == "3":
            search_tasks_by_title()
        elif choice == "4":
            print("Goodbye!")
            return 0
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    raise SystemExit(main())