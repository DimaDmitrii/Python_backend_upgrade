from dto.task import Task

class AbstractTaskModel:
    def get_tasks(self):
        return self.tasks
    
    def get_task(self, task_id: int) -> Task:
        pass

    def add_task(self, new_task: Task):
        pass

    def remove_task(self, task_id: int):
        pass
    