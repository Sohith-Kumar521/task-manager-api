from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Task Manager API")

# Task structure
class Task(BaseModel):
    id: int
    title: str
    completed: bool = False


tasks: List[Task] = []

@app.get("/")
def root():
    return {"message": "Task Manager API is running"}


@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return task

# View all tasks
@app.get("/tasks")
def get_tasks():
    return tasks

# Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks[index] = updated_task
            return updated_task
    return {"error": "Task not found"}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}
    return {"error": "Task not found"}
