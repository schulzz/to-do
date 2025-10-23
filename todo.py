# Simple To-Do List Application

todo_list = []

def show_menu():
    print("\n=== TO-DO LIST ===")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Delete Task")
    print("4. Exit")

def add_task():
    task = input("Enter a new task: ")
    todo_list.append(task)
    print(f"'{task}' has been added to the list.")

def show_tasks():
    if not todo_list:
        print("The list is empty!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(todo_list, 1):
            print(f"{i}. {task}")

def delete_task():
    show_tasks()
    try:
        task_num = int(input("Enter the task number to delete: "))
        removed = todo_list.pop(task_num - 1)
        print(f"'{removed}' has been deleted.")
    except (ValueError, IndexError):
        print("Invalid choice!")

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_t_
