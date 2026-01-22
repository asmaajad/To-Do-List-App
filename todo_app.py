import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    if not tasks:
        print("\n📭 No tasks found.")
        return

    print("\n📝 Your Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "✅" if task["completed"] else "❌"
        print(f"{index}. {status} {task['title']}")


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if title:
        tasks.append({"title": title, "completed": False})
        save_tasks(tasks)
        print("✅ Task added successfully.")
    else:
        print("❌ Task title cannot be empty.")


def complete_task(tasks):
    show_tasks(tasks)
    try:
        choice = int(input("Enter task number to mark complete: "))
        tasks[choice - 1]["completed"] = True
        save_tasks(tasks)
        print("✅ Task marked as completed.")
    except (ValueError, IndexError):
        print("❌ Invalid task number.")


def delete_task(tasks):
    show_tasks(tasks)
    try:
        choice = int(input("Enter task number to delete: "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"🗑️ Task '{removed['title']}' deleted.")
    except (ValueError, IndexError):
        print("❌ Invalid task number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n====== TO-DO LIST APP ======")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as completed")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
