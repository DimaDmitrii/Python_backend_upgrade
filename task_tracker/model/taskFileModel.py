import os
from model.AbstractJsonTaskModel import AbstractJsonTaskModel
from settings import OS_STORAGE_FILE

class TaskFileModel(AbstractJsonTaskModel):

    def __init__(self):
        if os.path.isfile(OS_STORAGE_FILE):
            return
        with open(OS_STORAGE_FILE, mode='a') as file:
            file.write(self._serialize_tasks([]))

    def read_info(self):
        with open(OS_STORAGE_FILE) as file:
            tasks = file.read()
            print("Задачи успешно получены из файла")
            return self._deserialize_tasks(tasks)
    
    def write_info(self, tasks):
        with open(OS_STORAGE_FILE, mode='w') as file:
            file.write(self._serialize_tasks(tasks))
            print("Информация о задачах в файле обновлена")
