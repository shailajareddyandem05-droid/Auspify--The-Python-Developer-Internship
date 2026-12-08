# To-Do List Application

## Project Description
This is a simple To-Do List application developed using Python. It helps users manage their daily tasks in an easy way. Users can add new tasks, view their task list, mark tasks as completed, and delete tasks whenever they are no longer needed.

I have also used a JSON file to store tasks, so the data will still be available even after closing and reopening the application.

## Features
- Add new tasks to the list.
- View all added tasks.
- Mark tasks as completed.
- Delete tasks that are no longer required.
- Automatically save tasks in a JSON file.
- Load previously saved tasks when the application starts.

## Technologies Used
- Python
- JSON
- VS Code

## How to Run the Application

1. Make sure Python is installed on your computer.
2. Download or clone this project.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python todo.py
```

6. The To-Do List menu will appear in the terminal.
7. Select an option and start managing your tasks.

## Sample Output

```text
============================
        MY TO-DO LIST
============================
1. Add a Task
2. View All Tasks
3. Complete a Task
4. Delete a Task
5. Exit

Choose an option (1-5): 1

What do you need to do? Complete Python assignment

Great! Your task has been added.
```

## Project Files

- `todo.py` – Contains the main Python program.
- `tasks.json` – Stores the tasks added by the user. This file is created automatically.

## What I Learned

While working on this project, I learned how to use Python functions, lists, dictionaries, file handling, and JSON. I also got practical experience in handling user input and building a simple menu-driven application.