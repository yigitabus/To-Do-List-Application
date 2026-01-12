import os
import time

FILENAME = "tasks.txt"

def load_tasks():
    tasks = []
    if not os.path.exists(FILENAME):
        return tasks

    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if "||" in line:
                    status, text = line.split("||", 1)
                    tasks.append({"status": status.strip(), "text": text.strip()})
    except Exception as e:
        print(f"Error reading file: {e}")
    
    return tasks

def save_tasks(tasks):
    try:
        with open(FILENAME, "w", encoding="utf-8") as f:
            for task in tasks:
                f.write(f"{task['status']} || {task['text']}\n")
    except Exception as e:
        print(f"Error saving file: {e}")

def list_tasks(tasks):
    print("\n--- TASK LIST ---")
    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks, 1):
        icon = "[x]" if task['status'] == "True" else "[ ]"
        status_text = "(Completed)" if task['status'] == "True" else ""
        print(f"{i}. {icon} {task['text']} {status_text}")
    print("-" * 30)

def add_task(tasks):
    print("\n--- ADD NEW TASK ---")
    text = input("Enter task description (Leave empty to cancel): ").strip()
    
    if not text:
        print("Operation cancelled.")
        return

    new_task = {"status": "False", "text": text}
    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully.")

def edit_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return

    try:
        selection = int(input("\nEnter the task number to edit: "))
        if 1 <= selection <= len(tasks):
            old_text = tasks[selection-1]['text']
            print(f"Editing: {old_text}")
            
            new_text = input("Enter new task text: ").strip()
            if new_text:
                tasks[selection-1]['text'] = new_text
                save_tasks(tasks)
                print("Task updated successfully.")
            else:
                print("Task text cannot be empty.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def toggle_status(tasks):
    list_tasks(tasks)
    if not tasks:
        return

    try:
        selection = int(input("\nEnter the task number to change status: "))
        if 1 <= selection <= len(tasks):
            current_status = tasks[selection-1]['status']
            new_status = "False" if current_status == "True" else "True"
            tasks[selection-1]['status'] = new_status
            
            save_tasks(tasks)
            msg = "Completed" if new_status == "True" else "Unmarked"
            print(f"Task status updated: {msg}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return

    try:
        selection = input("\nEnter task number to delete (or 'x' to cancel): ")
        if selection.lower() == 'x':
            return

        selection = int(selection)
        if 1 <= selection <= len(tasks):
            removed = tasks.pop(selection-1)
            save_tasks(tasks)
            print(f"Task '{removed['text']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def show_menu():
    print("\n=== TO-DO LIST APPLICATION ===")
    print("1. List Tasks")
    print("2. Add New Task")
    print("3. Edit Task")
    print("4. Toggle Task Status (Done/Undone)")
    print("5. Delete Task")
    print("6. Exit")

def main():
    print("Starting application... Loading data...")
    tasks = load_tasks()
    
    while True:
        show_menu()
        choice = input("\nSelect an option (1-6): ")

        if choice == '1':
            list_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            edit_task(tasks)
        elif choice == '4':
            toggle_status(tasks)
        elif choice == '5':
            delete_task(tasks)
        elif choice == '6':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")

if __name__ == "__main__":
    main()