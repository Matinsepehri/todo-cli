from Task_manager import Task_manager

ok = True


print("hello this is best todo list aplication")
print("\n")
tasks = Task_manager()
while ok:    
    print("select your work: ")
    print("1. adding task")
    print("\n")
    print("2. completed task")
    print("\n")
    print("3. removing task")
    print("\n")
    print("4. show tasks list")
    print("\n")
    print("5. exit")
    print("\n")
    user_work = int(input("send your choice number: "))
    
    if user_work == 1:
        title = input("input your title: ")
        tasks.add_task(title)
        print("youre todo list : ")
        tasks.show_list()

    if user_work == 2:
        print("what title you do: ")
        tasks.show_list()
        num = int(input("inpute your title number: "))
        tasks.complet_task(num)
        tasks.show_list()

    if user_work == 3:
        tasks.show_list()
        num = int(input("inpute number you want remove: "))
        tasks.remove_task(num)
        print("your task removing complete")

    if user_work == 4:
        tasks.show_list()

    if user_work == 5:
        print("thanks for using this app ")
        ok = False

