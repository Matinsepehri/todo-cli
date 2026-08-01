from Task import Task

class Task_manager:
    def __init__(self):
        self.tasks = []


    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)

    def remove_task(self, number):
        self.tasks.remove(self.tasks[number])

    def complet_task(self, number):
        self.tasks[number].complete = True

    def show_list(self):
        for i, task in enumerate(self.tasks):
            print(f"{i}. {task.title} = {task.complete}")
