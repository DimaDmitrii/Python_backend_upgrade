from fastapi import FastAPI
from service.taskService import TaskService

app = FastAPI()
task_s = TaskService(mode="c")

def test():
    from dto.task import Task
    print(task_s.get_tasks())
    task_s.add_task(Task(1, "Сделать домашнее задание", "in procces"))
    print(task_s.get_tasks())
    task_s.update_task(1)
    print(task_s.get_tasks())
    task_s.remove_task(1)
    print(task_s.get_tasks())
test()

@app.get("/tasks")
def get_tasks():
    task_s.get_tasks()

@app.post("/tasks")
def create_task(task):
    task_s.add_task(task)

@app.put("/tasks/{task_id}")
def update_task(task_id: int):
    task_s.update_task(task_id)

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    task_s.remove_task(task_id)

