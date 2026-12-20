"""
Program 2: Task Summary and Progress Analyzer
Collects its own task information and prints a progress report.
Works independently of Program 1.
"""

# Tuples: fixed options
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    # Asks how many tasks to analyze (0 or more).
    while True:
        text = input("How many tasks do you want to analyze? ").strip()
        if text.isdigit():
            return int(text)
        print("  Error: enter a whole number (0 or more).")


def get_title(number):
    # Asks for a non-empty task title.
    while True:
        title = input(f"Task {number} title: ").strip().title()
        if title == "":
            print("  Error: title cannot be empty.")
        else:
            return title


def get_from_options(prompt, options):
    # Asks until the user types a value that is in the options tuple.
    while True:
        value = input(f"{prompt} ({'/'.join(options)}): ").strip().title()
        if value in options:
            return value
        print(f"  Error: choose one of: {', '.join(options)}.")


def collect_tasks(count):
    # Collects title, category and status for each task; returns a list of tuples.
    collected = []
    for number in range(1, count + 1):
        print(f"\n--- Task {number} of {count} ---")
        title = get_title(number)
        category = get_from_options("Category", CATEGORIES)
        status = get_from_options("Status", STATUSES)
        collected.append((title, category, status))
    return collected


def calculate_completion(completed, total):
    # Returns completion percentage (0 when there are no tasks).
    if total == 0:
        return 0.0
    return completed / total * 100


def print_report(task_list):
    # Prints the full summary report.
    total = len(task_list)
    print("\n" + "=" * 40)
    print("     TASK SUMMARY AND PROGRESS REPORT")
    print("=" * 40)
    if total == 0:
        print("No tasks to analyze.")
        print("=" * 40)
        return

    pending_titles = []
    completed_titles = []
    category_counts = {}
    for category in CATEGORIES:
        category_counts[category] = 0

    for title, category, status in task_list:
        category_counts[category] += 1
        if status == "Completed":
            completed_titles.append(title)
        else:
            pending_titles.append(title)

    percentage = calculate_completion(len(completed_titles), total)

    print(f"Total tasks          : {total}")
    print(f"Completed tasks      : {len(completed_titles)}")
    print(f"Pending tasks        : {len(pending_titles)}")
    print(f"Completion percentage: {percentage:.2f}%")
    print("\nTasks per category:")
    for category in CATEGORIES:
        print(f"  {category:<10}: {category_counts[category]}")

    print("\nPending tasks:")
    if pending_titles:
        for title in pending_titles:
            print(f"  - {title}")
    else:
        print("  None")

    print("\nCompleted tasks:")
    if completed_titles:
        for title in completed_titles:
            print(f"  - {title}")
    else:
        print("  None")
    print("=" * 40)


def main():
    # Runs the analyzer: collect tasks, then print the report.
    print("=== TASK SUMMARY AND PROGRESS ANALYZER ===")
    count = get_task_count()
    task_list = collect_tasks(count)
    print_report(task_list)


if __name__ == "__main__":
    main()
