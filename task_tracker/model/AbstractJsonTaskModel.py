from typing import List
import json
from dto.task import Task
from model.AbstractTaskModel import AbstractTaskModel

class AbstractJsonTaskModel(AbstractTaskModel):

    def write_info(self, tasks: List[Task]):
        pass

    def read_info(self) -> List[Task]:
        pass

    @staticmethod
    def _serialize_tasks(tasks: List[Task]) -> json:
        return json.dumps([task.to_dict() for task in tasks])
    
    @staticmethod
    def _deserialize_tasks(parsed_json: str) -> List[Task]:
        return [Task.from_dict(task_info) for task_info in json.loads(parsed_json)]

    def get_tasks(self) -> List[Task]:
        return self.read_info()
    #     with open(self.file_name) as file:
    #         tasks = file.read()
    #         return self._deserialize_tasks(tasks)
    
    def get_task(self, task_id: int) -> Task:
        tasks = self.get_tasks()
        index = [task.id for task in tasks].index(task_id)
        return tasks[index]

    def add_task(self, new_task: Task):
        tasks = self.get_tasks()
        if isinstance(new_task, Task) and new_task.id not in [task.id for task in tasks]:
            tasks.append(new_task)

        self.write_info(tasks)
        # with open(self.file_name, mode='w') as file:
        #     file.write(self._serialize_tasks(tasks))

    def remove_task(self, task_id: int):
        tasks = self.get_tasks()
        index = [task.id for task in tasks].index(task_id)
        if index != -1:
            del tasks[index]
            self.write_info(tasks)
            # with open(self.file_name, mode='w') as file:
            #     # if len(tasks) < 1:
            #     #     file.write(self._serialize_tasks([]))
            #     file.write(self._serialize_tasks(tasks))
