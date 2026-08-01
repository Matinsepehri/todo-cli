import json
from Task import Task

def save(tasks):
    data = []

    for task in tasks:
        data.append(task.to_dict())

    with open(r"/home/lynx/workspace/py_project/todo_cli/data/tasks.json", "w") as file:
        json.dump(data, file, indent=4)


def load():

    try:
        with open(r"/home/lynx/workspace/py_project/todo_cli/data/tasks.json", "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        return []

    tasks = []

    for item in data:
        task = Task.from_dict(item)
        tasks.append(task)

    return tasks 