
import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    if not tasks:
        print("No tasks found!")
        return

    for index, task in enumerate(tasks, 1):
        status = "Done" if task["done"] else "Not Done"
        print(f"{index}. {task['title']} - {status}")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- Python Task Manager ---")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("Task added!")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number: "))
                tasks[number - 1]["done"] = True
                save_tasks(tasks)
                print("Task completed!")
            except (ValueError, IndexError):
                print("Invalid task number!")

        elif choice == "4":
            show_tasks(tasks)
            try:
                number = int(input("Task number: "))
                tasks.pop(number - 1)
                save_tasks(tasks)
                print("Task deleted!")
            except (ValueError, IndexError):
                print("Invalid task number!")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
