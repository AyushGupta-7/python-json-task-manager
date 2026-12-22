# Python Persistent Task Manager Using JSON

A simple command-line-based Task Manager built using Python that allows users to add, view, complete, and delete tasks. It uses JSON file handling to store tasks permanently, ensuring that task data remains available even after the program is closed.

## Features

- **Add Tasks:** Create and save new tasks.
- **View Tasks:** Display all saved tasks.
- **Complete Tasks:** Mark tasks as completed.
- **Delete Tasks:** Remove tasks from the task list.
- **Persistent Storage:** Automatically saves tasks in a JSON file.
- **Exception Handling:** Handles missing files, invalid JSON data, and file-related errors.
- **Menu-Driven Interface:** Easy-to-use command-line interface.

## Technologies Used

- Python 3
- JSON Module
- File Handling
- Exception Handling
- Lists and Dictionaries
- Functions and Loops

## Concepts Implemented

This project demonstrates the following Python concepts:

1. File handling using `open()`.
2. JSON serialization and deserialization.
3. Working with lists and dictionaries.
4. Creating and calling functions.
5. Loops and conditional statements.
6. Exception handling using `try-except`.
7. Persistent data storage.

## Project Structure

```text
Python-Task-Manager/
│
├── task_manager.py
├── tasks.json
└── README.md
```

**Note:** The `tasks.json` file is automatically created when tasks are saved, if it does not already exist.

## How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/your-username/Python-Task-Manager.git
```

**2. Navigate to the project directory**

```bash
cd Python-Task-Manager
```

**3. Run the Python program**

```bash
python task_manager.py
```

## How It Works

The application uses Python's built-in `json` module to store and retrieve task information.

- **Serialization:** Converts Python objects (lists and dictionaries) into JSON format using `json.dump()`.
- **Deserialization:** Reads JSON data and converts it back into Python objects using `json.load()`.

Tasks are stored in a local `tasks.json` file, allowing the application to retain data between different program executions.

## Example Task Data

The JSON file stores tasks in the following format:

```json
[
    {
        "id": 1,
        "task": "Learn Python",
        "completed": false
    },
    {
        "id": 2,
        "task": "Build a Task Manager",
        "completed": true
    }
]
```

## Learning Outcomes

Through this project, I practiced:

- Working with JSON data in Python.
- Implementing CRUD operations (Create, Read, Update, Delete).
- Managing application data using file handling.
- Writing modular and reusable Python functions.
- Handling errors and maintaining persistent application data.

## Future Improvements

- Add task priority levels.
- Include task deadlines.
- Add search and filter functionality.
- Implement task categories.
- Add a graphical user interface (GUI).

---

**Project Type:** Python Beginner Project

**Purpose:** Python Programming Practice and Learning
