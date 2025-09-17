from model.taskListModel import TaskListModel
from model.taskFileModel import TaskFileModel
from model.taskCloudModel import TaskCloudModel
from dto.task import Task

class TaskService:
    TASK_STORAGE_MODE = [
        'l', # LIST
        'f', # FILE
        'c', # CLOUD
    ]

    def __init__(self, mode="l", **kvargs):
        self.mode = mode

    def __open_model(self):
        match self.mode:
            case 'l':
                model = TaskListModel()
            case 'f':
                model = TaskFileModel()
            case 'c':
                model = TaskCloudModel()
            case _:
                model = TaskListModel()
        return model

    def get_tasks(self):
        model = self.__open_model()
        return model.get_tasks()

    def add_task(self, new_task: Task):
        model = self.__open_model()
        model.add_task(new_task)
    
    def update_task(self, task_id):
        model = self.__open_model()
        old_task = model.get_task(task_id)
        new_task = Task(old_task.id, old_task.name, old_task.status, old_task.decision)
        model.remove_task(task_id)
        new_task.status = 'finished'
        model.add_task(new_task)

    def remove_task(self, task_id: int):
        model = self.__open_model()
        model.remove_task(task_id)
