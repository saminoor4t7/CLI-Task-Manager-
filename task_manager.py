"""
Program 1: CLI Task Manager
Menu-based application to add, view, search, update, delete,
filter and count daily tasks.
"""

# Tuples: fixed options that never change
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Global data: the task list and the next unique ID
tasks = []
next_task_id = 1


def get_non_empty(prompt):
    # Asks until the user types something that is not empty.
    while True:
        text = input(prompt).strip()
        if text == "":
            print("  Error: this field cannot be empty.")
        else:
            return text


def choose_option(title, options):
    # Shows numbered options and returns the chosen one (number or name accepted).
    print(title)
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")
    while True:
        choice = input("Your choice: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        if choice.title() in options:
            return choice.title()
        print("  Error: invalid choice. Try again.")


def get_task_id(prompt):
    # Asks for a task ID and returns it as an integer (re-asks if not a number).
    while True:
        text = input(prompt).strip()
        if text.isdigit():
            return int(text)
        print("  Error: task ID must be a whole number.")


def find_task_by_id(task_id):
    # Returns the task with the given ID, or None if not found.
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def print_task(task):
    # Prints the details of one task.
    print(f"  ID: {task['id']} | Title: {task['title']} | "
          f"Description: {task['description']} | "
          f"Category: {task['category']} | Status: {task['status']}")


def add_task():
    # Option 1: creates a new task with a unique ID and Pending status.
    global next_task_id
    print("\n--- Add New Task ---")
    title = get_non_empty("Task title: ").title()
    description = get_non_empty("Task description: ")
    category = choose_option("Select category:", CATEGORIES)

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    next_task_id += 1
    print(f"Task added successfully with ID {task['id']}.")


def display_tasks():
    # Option 2: prints every task, or a message if the list is empty.
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks available.")
        return
    for task in tasks:
        print_task(task)


def search_task():
    # Option 3: searches by task ID or by (part of) the title.
    print("\n--- Search Task ---")
    keyword = get_non_empty("Enter task ID or title: ")
    found = []
    for task in tasks:
        if keyword.isdigit() and task["id"] == int(keyword):
            found.append(task)
        elif keyword.lower() in task["title"].lower():
            found.append(task)
    if len(found) == 0:
        print("Task not found.")
    else:
        print(f"Found {len(found)} matching task(s):")
        for task in found:
            print_task(task)


def update_status():
    # Option 4: changes a task's status to Pending or Completed.
    print("\n--- Update Task Status ---")
    if len(tasks) == 0:
        print("No tasks available to update.")
        return
    task = find_task_by_id(get_task_id("Enter task ID: "))
    if task is None:
        print("Error: no task with that ID.")
        return
    new_status = choose_option("Select new status:", STATUSES)
    task["status"] = new_status
    print(f"Task {task['id']} status updated to {new_status}.")


def delete_task():
    # Option 5: removes a task by ID and confirms.
    print("\n--- Delete Task ---")
    if len(tasks) == 0:
        print("No tasks available to delete.")
        return
    task = find_task_by_id(get_task_id("Enter task ID: "))
    if task is None:
        print("Error: no task with that ID.")
        return
    tasks.remove(task)
    print(f"Task {task['id']} ('{task['title']}') deleted successfully.")


def show_by_category():
    # Option 6: shows only the tasks of one chosen category.
    print("\n--- Tasks by Category ---")
    category = choose_option("Select category:", CATEGORIES)
    count = 0
    for task in tasks:
        if task["category"] == category:
            print_task(task)
            count += 1
    if count == 0:
        print(f"No tasks in the {category} category.")


def count_tasks():
    # Option 7: shows total, pending and completed counts.
    pending = 0
    completed = 0
    for task in tasks:
        if task["status"] == "Pending":
            pending += 1
        else:
            completed += 1
    print("\n--- Task Count ---")
    print(f"Total tasks    : {len(tasks)}")
    print(f"Pending tasks  : {pending}")
    print(f"Completed tasks: {completed}")


def show_menu():
    # Prints the main menu.
    print("\n" + "=" * 34)
    print("        CLI TASK MANAGER")
    print("=" * 34)
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")


def main():
    # Keeps showing the menu until the user chooses Exit.
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            show_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Goodbye! Thank you for using CLI Task Manager.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
