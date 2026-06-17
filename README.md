To-Do List Manager (Python)

Overview

This is a simple command-line To-Do List Manager built using Python. It allows users to manage their daily tasks by adding, viewing, and deleting tasks through an interactive menu-driven interface.

The project demonstrates the use of Python fundamentals such as:

* Functions
* Lists
* Loops
* Conditional statements
* Exception handling
* User input

⸻

Features

* View all tasks
* Add new tasks
* Delete existing tasks
* User-friendly menu interface
* Handles invalid inputs gracefully
* Runs continuously until the user chooses to exit

⸻

Technologies Used

* Python 3.x

No external libraries are required.

⸻

Project Structure

To-Do-List-Manager/
     │
task-3.py
     |
README.md

⸻

How It Works

When the program starts, it displays the following menu:

To-do List:
1. View Tasks
2. Add Task
3. Delete Task
4. Exit

The user selects an option by entering a number between 1 and 4.

Option 1: View Tasks

Displays all current tasks in the list.

Example:

Your Tasks:
1. Complete Python assignment
2. Buy groceries

If there are no tasks:

No tasks found.

⸻

Option 2: Add Task

Prompts the user to enter a new task and stores it in the task list.

Example:

Enter the task:
Finish project report
Task added successfully!

⸻

Option 3: Delete Task

Deletes a task based on its task number.

Example:

Enter the task number to delete:
2
Deleted task: Buy groceries

The program also handles invalid task numbers and non-numeric inputs.

⸻

Option 4: Exit

Terminates the application.

Example:

Exiting Task Manager. Goodbye!

⸻

Sample Output

To-do List:
1. View Tasks
2. Add Task
3. Delete Task
4. Exit
Choose an option (1-4): 2
Enter the task:
Study Python
Task added successfully!
Choose an option (1-4): 1
Your Tasks:
1. Study Python

