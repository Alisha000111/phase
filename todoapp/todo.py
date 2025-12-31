# Evolution of Todo: Phase I Console MVP

import sys

# --- Data Layer ---
# State management (In-memory)
tasks = []
next_id = 1

def add_task(title, description=""):
    """Core logic to add a task."""
    global next_id
    task = {
        "id": next_id,
        "title": title.strip(),
        "description": description.strip(),
        "is_completed": False
    }
    tasks.append(task)
    next_id += 1
    return task

def find_task_by_id(task_id):
    """Utility to find a task by its ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def delete_task(task_id):
    """Core logic to delete a task."""
    global tasks
    task = find_task_by_id(task_id)
    if task:
        tasks = [t for t in tasks if t["id"] != task_id]
        return True
    return False

# --- CLI UI Layer ---

def show_menu():
    """Displays the main menu."""
    print("\n=== Evolution of Todo: Phase I ===")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    return input("Select an option: ")

def handle_add_task():
    """UI handler for adding a task."""
    title = input("Enter Task Title (mandatory): ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return

    description = input("Enter Task Description (optional): ").strip()
    task = add_task(title, description)
    print(f"Success: Task [{task['id']}] '{task['title']}' added.")

def handle_view_tasks():
    """UI handler for viewing tasks."""
    if not tasks:
        print("\nYour task list is empty.")
        return

    print("\nID  | Status | Title")
    print("-" * 30)
    for task in tasks:
        status = "[X]" if task["is_completed"] else "[ ]"
        print(f"{task['id']: <3} | {status: <6} | {task['title']}")

def handle_toggle_status():
    """UI handler for toggling completion status."""
    task_id_input = input("Enter Task ID to toggle: ").strip()
    try:
        task_id = int(task_id_input)
        task = find_task_by_id(task_id)
        if task:
            task["is_completed"] = not task["is_completed"]
            new_status = "completed" if task["is_completed"] else "incomplete"
            print(f"Success: Task {task_id} is now {new_status}.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")

def handle_update_task():
    """UI handler for updating a task."""
    task_id_input = input("Enter Task ID to update: ").strip()
    try:
        task_id = int(task_id_input)
        task = find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current Title: {task['title']}")
        new_title = input("Enter New Title (leave blank to keep current): ").strip()
        print(f"Current Description: {task['description']}")
        new_description = input("Enter New Description (leave blank to keep current): ").strip()

        if new_title:
            task["title"] = new_title
        if new_description:
            task["description"] = new_description

        print(f"Success: Task {task_id} updated.")
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")

def handle_delete_task():
    """UI handler for deleting a task."""
    task_id_input = input("Enter Task ID to delete: ").strip()
    try:
        task_id = int(task_id_input)
        if delete_task(task_id):
            print(f"Success: Task {task_id} deleted.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")

def main():
    """Main application loop."""
    while True:
        choice = show_menu()

        if choice == "1":
            handle_add_task()
        elif choice == "2":
            handle_view_tasks()
        elif choice == "3":
            handle_update_task()
        elif choice == "4":
            handle_delete_task()
        elif choice == "5":
            handle_toggle_status()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Error: Invalid option. Please select 1-6.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user. Goodbye!")
        sys.exit(0)
