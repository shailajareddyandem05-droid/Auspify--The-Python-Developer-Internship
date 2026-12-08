
import json
import os

FILE_NAME = "tasks.json"


# Load previously saved tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)
                return tasks
        except (json.JSONDecodeError, OSError):
            print("Unable to load tasks. Starting fresh.")

    return []


# Save tasks whenever there is a change
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a new task to the list
def add_task(tasks):
    task = input("What do you need to do? ").strip()

    if task == "":
        print("Please enter a task name.")
        return

    new_task = {
        "name": task,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)

    print("Great! Your task has been added.")


# Show all the tasks
def view_tasks(tasks):
    if len(tasks) == 0:
        print("\nYour to-do list is empty.")
        return

    print("\n------ MY TO-DO LIST ------")

    for i, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Done"
        else:
            status = "Not Done"

        print(f"{i}. {task['name']} - {status}")


# Update a task when it is finished
def complete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("\nEnter the task number you completed: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks(tasks)
            print("Well done! Task completed.")
        else:
            print("That task number doesn't exist.")

    except ValueError:
        print("Please enter a number.")


# Remove a task from the list
def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("\nEnter the task number to delete: "))

        if 1 <= number <= len(tasks):
            deleted = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"'{deleted['name']}' has been removed.")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Main menu of the application
def main():
    tasks = load_tasks()

    while True:
        print("\n============================")
        print("        MY TO-DO LIST")
        print("============================")
        print("1. Add a Task")
        print("2. View All Tasks")
        print("3. Complete a Task")
        print("4. Delete a Task")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            save_tasks(tasks)
            print("\nYour tasks are saved successfully!")
            print("Thanks for using the To-Do List. Goodbye!")
            break

        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
