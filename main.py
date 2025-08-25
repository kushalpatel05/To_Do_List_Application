import json
import os

filename = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(filename, "w") as file:
        json.dump(tasks, file, indent=4)

# Add a new task
def add_task(task):
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print(f"Task added: {task}")

# List all tasks
def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found ✅")
        return
    
    for i, t in enumerate(tasks, start=1):
        status = "✔️  Done" if t["done"] else "❌ Not Done"
        print(f"{i}. {t['task']} - {status}")

# Delete a task
def delete_task(index):
    tasks = load_tasks()
    try:
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Task deleted: {removed['task']}")
    except IndexError:
        print("Error: Task not found!")

# Mark task as completed
def mark_done(index):
    tasks = load_tasks()
    try:
        tasks[index - 1]["done"] = True
        save_tasks(tasks)
        print(f"Task marked as done: {tasks[index - 1]['task']}")
    except IndexError:
        print("Error: Task not found!")

# Command-line menu
def menu():
    while True:
        print("\n--- To-Do List ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            task = input("Enter task: ")
            add_task(task)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            list_tasks()
            try:
                index = int(input("Enter task number to delete: "))
                delete_task(index)
            except ValueError:
                print("Invalid input! Please enter a number.")
        elif choice == "4":
            list_tasks()
            try:
                index = int(input("Enter task number to mark as done: "))
                mark_done(index)
            except ValueError:
                print("Invalid input! Please enter a number.")
        elif choice == "5":
            print("Goodbye!👋")
            break
        else:
            print("Invalid choice! Please enter a number between 1-5.")

if __name__ == "__main__":
    menu()
