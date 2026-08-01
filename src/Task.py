class Task:
    def __init__(self, title):
        self.title = title
        self.complete = False

    def to_dict(self):
        return {
            "title" : self.title,
            "completed" : self.complete
        }


    @classmethod
    def from_dict(cls, data):
        task = cls(data["title"])
        task.complete = data["completed"]
        return task





  
