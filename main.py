from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tasks = []
task_id_counter = 1

class Task(BaseModel):
    title: str


@app.get("/")
def read_root():
    return {"message": "Task API running successfully!"}


@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}


@app.post("/tasks")
def add_task(task: Task):
    global task_id_counter

    new_task = {
        "id": task_id_counter,
        "title": task.title
    }

    tasks.append(new_task)
    task_id_counter += 1

    return {"message": "Task added", "task": new_task}


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            return {"message": "Task updated", "task": task}

    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}

    raise HTTPException(status_code=404, detail="Task not found")