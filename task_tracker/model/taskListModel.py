from dto.task import Task
from model.AbstractTaskModel import AbstractTaskModel

class TaskListModel(AbstractTaskModel):
    tasks: list = []

    def get_tasks(self):
        return self.tasks
    
    def get_task(self, task_id: int) -> Task:
        index = [task.id for task in self.tasks].index(task_id)
        return self.tasks[index]

    def add_task(self, new_task: Task):
        if isinstance(new_task, Task):
            self.tasks.append(new_task)

    def remove_task(self, task_id: int):
        index = [task.id for task in self.tasks].index(task_id)
        if index != -1:
            del self.tasks[index]
