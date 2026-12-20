# Project Studio: CLI Task Manager

## 1. Project Title and Overview
**CLI Task Manager** is a command-line application, written in Python, that helps a user organize daily tasks. It consists of two separate programs:

1. `task_manager.py` – an interactive, menu-based task manager.
2. `task_summary_analyzer.py` – an independent program that collects task information and prints a progress report.

```
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```

## 2. Description of Both Programs

### Program 1 – `task_manager.py`
A menu keeps running until the user chooses **Exit**. Menu options:

| Option | Feature |
|--------|---------|
| 1 | **Add task** – title, description, category (Study / Work / Personal / Health). Unique auto-increment ID, status starts as `Pending`. Empty title/description is rejected. |
| 2 | **Display all tasks** – ID, title, description, category, status (or a "no tasks" message). |
| 3 | **Search** – by task ID or by title (partial, case-insensitive); message if not found. |
| 4 | **Update status** – `Pending` or `Completed`; task ID and status choice are validated. |
| 5 | **Delete task** – by ID, with a confirmation message; invalid IDs handled. |
| 6 | **Tasks by category** – shows only the chosen category. |
| 7 | **Count tasks** – total, pending, completed. |
| 8 | **Exit** |

Invalid menu choices show a message and do not crash the program. Categories and statuses can be chosen by number or by name.

### Program 2 – `task_summary_analyzer.py`
Works completely on its own (it does not use Program 1's data). It asks how many tasks to analyze, then collects title, category and status for each task, validating every value. Tasks are stored as tuples inside a list. The report shows:

* Total, completed and pending task counts
* Number of tasks in each category
* Completion percentage (2 decimals)
* List of pending tasks and list of completed tasks
* A "No tasks to analyze" message when the count is zero

## 3. Python Concepts Used
* **Variables and data types** – `int`, `float`, `str`, `bool`, `dict`, `list`, `tuple`
* **`input()` / `print()`** and **f-strings** for formatted output
* **Conditionals** – `if`, `elif`, `else` for menu handling and validation
* **Loops** – `while` for the menu and re-asking invalid input; `for` for displaying, searching, filtering and counting
* **Functions, parameters and return values** – each feature is its own function
* **Local and global scope** – global `tasks` list and `next_task_id` (changed with the `global` keyword); everything else is local
* **String methods** – `.strip()`, `.title()`, `.lower()`, `.isdigit()`
* **Lists** – `.append()`, `.remove()`, `len()`, list of dictionaries (Program 1) and list of tuples (Program 2)
* **Tuples** – fixed `CATEGORIES` and `STATUSES` options
* **Searching and filtering** data with loops and conditions
* **Input validation** – empty values, non-numeric IDs, invalid choices
* `if __name__ == "__main__":`

## 4. How to Run Both Programs
Requires Python 3.8 or higher. Open a terminal in the project folder and run each program separately:

```bash
python task_manager.py
python task_summary_analyzer.py
```
(Use `python3` on Linux/macOS.)

## 5. Sample Input and Output

### Program 1 – `task_manager.py`
```
==================================
        CLI TASK MANAGER
==================================
1. Add a new task
...
8. Exit
Enter your choice (1-8): 1

--- Add New Task ---
Task title: finish report
Task description: Write final project report
Select category:
  1. Study
  2. Work
  3. Personal
  4. Health
Your choice: 2
Task added successfully with ID 1.

Enter your choice (1-8): 2

--- All Tasks ---
  ID: 1 | Title: Finish Report | Description: Write final project report | Category: Work | Status: Pending

Enter your choice (1-8): 4

--- Update Task Status ---
Enter task ID: 1
Select new status:
  1. Pending
  2. Completed
Your choice: 2
Task 1 status updated to Completed.

Enter your choice (1-8): 8
Goodbye! Thank you for using CLI Task Manager.
```

### Program 2 – `task_summary_analyzer.py`
Input: 4 tasks – Read Book (Study, Completed), Fix Bug (Work, Pending), Write Notes (Study, Pending), Gym (Health, Completed)
```
========================================
     TASK SUMMARY AND PROGRESS REPORT
========================================
Total tasks          : 4
Completed tasks      : 2
Pending tasks        : 2
Completion percentage: 50.00%

Tasks per category:
  Study     : 2
  Work      : 1
  Personal  : 0
  Health    : 1

Pending tasks:
  - Fix Bug
  - Write Notes

Completed tasks:
  - Read Book
  - Gym
========================================
```

## 6. Unit Cases & Test Cases with Test Results
All tests below were executed by running the programs with the listed inputs.

### Program 1 – `task_manager.py`
| # | Scenario | Input | Expected | Actual | Status |
|---|----------|-------|----------|--------|--------|
| 1 | View tasks when list is empty | Menu 2 | "No tasks available." | "No tasks available." | Pass |
| 2 | Count tasks when list is empty | Menu 7 | Total 0, Pending 0, Completed 0 | 0 / 0 / 0 | Pass |
| 3 | Add a valid task | Title `finish report`, description, category 2 | Task added with ID 1, status Pending, title becomes "Finish Report" | Same | Pass |
| 4 | Empty task title | `""`, then `"  "` (spaces) | Error, asks again | "this field cannot be empty" (twice) | Pass |
| 5 | Empty description | `""` | Error, asks again | "this field cannot be empty" | Pass |
| 6 | Invalid category | `9`, `sports` | Error, asks again | "invalid choice" (twice) | Pass |
| 7 | Category by name | `study` | Accepted as Study | Task added | Pass |
| 8 | Search existing task by ID | `1` | Task details shown | Task 1 shown | Pass |
| 9 | Search by title (exact and partial) | `gym`, `book` | Matching task shown | "Gym" and "Buy Books" found | Pass |
| 10 | Search non-existing task | `zzz`, `99` | "Task not found." | "Task not found." (both) | Pass |
| 11 | Update status to Completed | ID 1, option 2 | Status updated | "status updated to Completed" and display shows Completed | Pass |
| 12 | Update status back to Pending | ID 1, option 1 | Status updated | "status updated to Pending" | Pass |
| 13 | Update with unavailable ID | `99` | Error message | "no task with that ID" | Pass |
| 14 | Update with non-numeric ID | `abc` | Error, asks again | "task ID must be a whole number" | Pass |
| 15 | Update with invalid status choice | `7` | Error, asks again | "invalid choice" | Pass |
| 16 | Delete when list is empty | Menu 5 | Message, no crash | "No tasks available to delete." | Pass |
| 17 | Delete existing task | ID 1 (Task A) | Confirmation message | "Task 1 ('Task A') deleted successfully." and task is gone from list | Pass |
| 18 | Delete unavailable ID | `7` | Error message | "no task with that ID" | Pass |
| 19 | Delete with non-numeric ID | `x` | Error, asks again | "task ID must be a whole number" | Pass |
| 20 | IDs stay unique after deletion | Add A (ID 1), add B (ID 2), delete ID 2, add C | New task gets a new ID, not a reused one | C received ID 3 | Pass |
| 21 | Display tasks by category (has tasks) | Study with 2 tasks | Only Study tasks listed | IDs 1 and 3 only | Pass |
| 22 | Display tasks by category (none) | Personal, Health | "No tasks in the ... category." | Message shown for both | Pass |
| 23 | Count tasks | 3 tasks, 1 completed | Total 3, Pending 2, Completed 1 | 3 / 2 / 1 | Pass |
| 24 | Invalid menu option | `0`, `abc`, empty, `9` | "Invalid choice" message, menu shown again | Message shown each time, no crash | Pass |
| 25 | Exit | `8` | Goodbye message, program ends | "Goodbye! Thank you for using CLI Task Manager." | Pass |

### Program 2 – `task_summary_analyzer.py`
| # | Scenario | Input | Expected | Actual | Status |
|---|----------|-------|----------|--------|--------|
| 1 | Multiple valid tasks, mixed status, two in the same category | Read Book (Study, Completed), Fix Bug (Work, Pending), Write Notes (Study, Pending), Gym (Health, Completed) | Total 4, Completed 2, Pending 2, 50.00%, Study 2 / Work 1 / Personal 0 / Health 1 | Same; lists correct | Pass |
| 2 | Zero tasks (boundary) | `0` | "No tasks to analyze." | "No tasks to analyze." | Pass |
| 3 | Non-numeric task count | `x` | Error, asks again | "enter a whole number (0 or more)" | Pass |
| 4 | Empty task title | `""`, `"  "` | Error, asks again | "title cannot be empty" (twice) | Pass |
| 5 | Invalid category | `sports`, `hobby` | Error, asks again | "choose one of: Study, Work, Personal, Health" (twice) | Pass |
| 6 | Invalid status | `done` | Error, asks again | "choose one of: Pending, Completed" | Pass |
| 7 | All tasks completed | 2 completed tasks | 100.00%, pending list "None" | 100.00%, "None" | Pass |
| 8 | All tasks pending | 2 pending tasks | 0.00%, completed list "None" | 0.00%, "None" | Pass |
| 9 | Single task (boundary), input in capitals | `only task`, `personal`, `COMPLETED` | Accepted, 100.00%, title "Only Task" | Same | Pass |
| 10 | Multiple tasks in the same category | Two Study tasks | Study count = 2 | Study : 2 | Pass |

**Result: all 35 test cases passed.**

## 7. Author Details
* **Name:** Sami
* **GitHub Username:** `YOUR_GITHUB_USERNAME`
* **GitHub Repository URL:** `https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager`
* **Email:** `YOUR_EMAIL@example.com`
