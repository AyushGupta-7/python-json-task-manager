import json
import os

FILE_NAME = "task.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    task_name = str(input("Enter task name: "))

    task = {
        "id": len(tasks) + 1,
        "name": task_name,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available")
        return

    print("\n----- YOUR TASKS -----")

    for task in tasks:
        status = "Completed" if task['completed'] else "Pending"

        print(f"ID: {task["id"]}")
        print(f"Name: {task["name"]}")
        print(f"Status: {status}")
        print("---------------------------")


def complete_task(tasks):
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task marked as completed")
            return

    print("Task not found")


def delete_task(tasks):
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"Task deleted successfully!")
            return

    print("Task not found")


def main():

    tasks = load_tasks()

    while True:

        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Exiting Task Manager...")
            break

        else:
            print("Invalid choice. Try again.")


main()
