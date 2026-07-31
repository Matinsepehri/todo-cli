from Task import Task

class Task_manager:
    def __init__(self):
        self.tasks = []


    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)

    def remove_task(self, title):
        for task in self.tasks:
            if title == task.title:
                del task
                print("oh this task is removed")

            else:
                print("this task not in list ")
                print("if you want add task")
                add = int(input("input number 1 if not input 0: "))
                if add == 1:
                    self.add_task(title)
                else:
                    break

    def complet_task(title):
        for task in self.tasks:
            if title == task.title:
                task.complete = True
                print("your title is done")
            else:
                print("this task not in list ")

    