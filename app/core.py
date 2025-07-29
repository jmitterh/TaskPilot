import asyncio
class Task:
    def __init__(self, name):
        """
        Initialize a task with a given name.
        Args:
            name (str): The name of the task.
        The task is initially queued.
        """
        self.name = name
        self.status = "queued"

    def process(self):
        import time
        self.status = "processing"
        time.sleep(3)  # Simulate delay
        self.status = "done"

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        return task

    def get_tasks(self):
        return self.tasks