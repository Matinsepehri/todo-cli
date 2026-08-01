from Task_manager import Task_manager

ok = True


print("Welcome to Todo CLI")
print("\n")
tasks = Task_manager()
while ok:    
    print("Select an option from the menu below: ")
    print("1. Add a new task")
    print("2. Mark a task as completed")
    print("3. Remove a task")
    print("4. View all tasks")
    print("5. Exit")
    user_work = int(input("send your choice number: "))
    
    if user_work == 1:
        title = input("Enter the task title: ")
        tasks.add_task(title)
        print("Task added successfully.")
        print("youre todo list : ")
        tasks.show_list()

    elif user_work == 2:
        print("Your task:  ")
        tasks.show_list()
        num = int(input("Enter the task number to mark as completed: "))
        tasks.complet_task(num)
        print("Task marked as completed.")
        tasks.show_list()

    elif user_work == 3:
        tasks.show_list()
        num = int(input("Enter the task number to remove: "))
        tasks.remove_task(num)
        print("Task removed successfully.")

    elif user_work == 4:
        print("your task: ")
        tasks.show_list()

    elif user_work == 5:
        print("Thank you for using Todo CLI! ")
        print("Good bye")
        ok = False

    else:
        break
