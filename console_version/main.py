# To-Do List
# Developed by: Anuj Yadav
# Language: Python
# Storage: JSON File

from todo import (
    load_tasks, save_tasks, add_task, remove_task, view_tasks,
    update_task, mark_task_done, mark_task_incomplete, set_task_priority
)

def main():
    """Main menu for the To-Do List application"""
    load_tasks()  # Load tasks from file at startup
    
    while True:
        print("\nTo-Do List Application")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Update Task")
        print("5. Mark Task as Done")
        print("6. Mark Task as Incomplete")
        print("7. Set Task Priority")
        print("8. Exit")
        choice = input("Enter your choice: ")
            
        if choice == '1':
            task = input("Enter the task to add: ")
            priority = input("Enter priority (High/Normal/Low) [default: Normal]: ").strip() or "Normal"
            add_task(task, priority)
        elif choice == '2':
            task = input("Enter the task to remove: ")
            remove_task(task)
        elif choice == '3':
            view_tasks()
        elif choice == '4':
            old_task = input("Enter the task to update: ")
            new_task = input("Enter the new task: ")
            update_task(old_task, new_task)
        elif choice == '5':
            task = input("Enter the task to mark as done: ")
            mark_task_done(task)
        elif choice == '6':
            task = input("Enter the task to mark as incomplete: ")
            mark_task_incomplete(task)
        elif choice == '7':
            task = input("Enter the task name: ")
            priority = input("Enter priority (High/Normal/Low): ")
            set_task_priority(task, priority)
        elif choice == '8':
            print("Exiting the application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
