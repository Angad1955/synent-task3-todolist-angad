#To-do list

def show_menu():
    print("\nTo-do List: ")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

def task_manager():
    tasks = []
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            print("\nYour Tasks:")
            if not tasks:
                print("No tasks found.")
            else:
                for idx, task in enumerate(tasks, 1):
                    print(f"{idx}. {task}")

        elif choice == '2':
            new_task = input("Enter the task: ")
            tasks.append(new_task)
            print("Task added successfully!")

        elif choice == '3':
            if not tasks:
                print("Nothing to delete.")
                continue
            try:
                task_num = int(input("Enter the task number to delete: "))
                if 1 <= task_num <= len(tasks):
                    removed = tasks.pop(task_num - 1)
                    print(f"Deleted task: {removed}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

task_manager()
