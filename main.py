import os

tasks = []

# Load tasks from file if it exists
if os.path.exists("tasks.txt"):
    with open("tasks.txt", "r") as file:
        for line in file:
            title, done = line.strip().split("|")
            tasks.append({"title": title, "done": done == "True"})

while True:
    print("\nSmart Task Tracker")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Enter task: ")
        tasks.append({"title": title, "done": False})
        print("Task added!")

    elif choice == "2":
        print("\nYour tasks:")
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "[x]" if task["done"] else "[ ]"
                print(f"{i}. {status} {task['title']}")

    elif choice == "3":
        num = int(input("Enter task number to mark as done: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("Task marked as done!")
        else:
            print("Invalid task number.")

    elif choice == "4":
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print("Deleted:", removed["title"])
        else:
            print("Invalid task number.")

    elif choice == "5":
        # Save tasks before exiting
        with open("tasks.txt", "w") as file:
            for task in tasks:
                file.write(task["title"] + "|" + str(task["done"]) + "\n")
        print("Tasks saved. Goodbye!")
        break

    else:
        print("Invalid option.")