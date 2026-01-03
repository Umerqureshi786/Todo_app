import sys
from src.services.task_manager import TaskManager

class TodoApp:
    def __init__(self):
        self.task_manager = TaskManager()

    def run(self):
        while True:
            print("\n--- Todo App ---")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Update Task")
            print("4. Delete Task")
            print("5. Mark Complete/Incomplete")
            print("6. Exit")
            
            choice = input("Select an option: ").strip()
            
            if choice == "1":
                self.handle_add_task()
            elif choice == "2":
                self.handle_view_tasks()
            elif choice == "3":
                self.handle_update_task()
            elif choice == "4":
                self.handle_delete_task()
            elif choice == "5":
                self.handle_toggle_complete()
            elif choice == "6":
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Invalid option, please try again.")

    def handle_add_task(self):
        print("\n[Add Task]")
        title = input("Title: ").strip()
        if not title:
            print("Error: Title cannot be empty.")
            return
            
        description = input("Description (optional): ").strip()
        if not description:
            description = None
            
        try:
            task = self.task_manager.add_task(title, description)
            print(f"Task created successfully! ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_tasks(self):
        print("\n[View Tasks]")
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return
            
        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            print(f"[ID: {task.id}] {status} {task.title}")

    def handle_update_task(self):
        print("\n[Update Task]")
        try:
            task_id = int(input("Task ID: ").strip())
        except ValueError:
            print("Error: Invalid ID.")
            return

        title = input("New Title (leave blank to keep): ").strip()
        description = input("New Description (leave blank to keep): ").strip()
        
        # Convert empty strings to None so service knows to ignore them
        # Wait, requirements say "User may provide a new title... Only the provided fields change"
        # Service expects None to skip update.
        
        title_arg = title if title else None
        desc_arg = description if description else None
        
        try:
            self.task_manager.update_task(task_id, title=title_arg, description=desc_arg)
            print("Task updated successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_toggle_complete(self):
        print("\n[Toggle Completion]")
        try:
            task_id = int(input("Task ID: ").strip())
            task = self.task_manager.toggle_complete(task_id)
            status = "completed" if task.completed else "incomplete"
            print(f"Task marked as {status}.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete_task(self):
        print("\n[Delete Task]")
        try:
            task_id = int(input("Task ID: ").strip())
            self.task_manager.delete_task(task_id)
            print("Task deleted successfully.")
        except ValueError as e:
            print(f"Error: {e}")
