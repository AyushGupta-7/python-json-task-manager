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
        print(f"Status: {task[status]}")
        print("---------------------------")


def complete_task(tasks):
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task[id] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task {task[id]} marked as completed")
            return

    print("Task not found")


def delete_task(tasks):
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task[id] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"Task {task[id]} is deleted successfully!")
            return

    print("Task not found")