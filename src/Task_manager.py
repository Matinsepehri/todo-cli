from Task import Task
from storage import save, load

class Task_manager:
    def __init__(self):
        self.tasks = load()


    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        save(self.tasks)

    def remove_task(self, number):
        self.tasks.remove(self.tasks[number])
        save(self.tasks)

    def complet_task(self, number):
        self.tasks[number].complete = True
        save(self.tasks)

    def show_list(self):
        for i, task in enumerate(self.tasks):
            print(f"{i}. {task.title} = {task.complete}")
