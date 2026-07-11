from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="To-Do List API")

# In-memory storage for tasks
tasks_db = []
# Counter to automatically generate unique task IDs
id_counter = 1

# Pydantic schema for creating/updating a task
class TaskSchema(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

# Pydantic schema for API responses (includes the ID)
class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

@app.get("/", tags=["Root"])
def root():
    return {"message": "To-Do List API is running. Visit /docs for Swagger UI."}

# 1. CREATE: Add a new task
@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskSchema):
    global id_counter
    new_task = {
        "id": id_counter,
        "title": task.title,
        "description": task.description,
        "completed": task.completed
    }
    tasks_db.append(new_task)
    id_counter += 1
    return new_task

# 2. READ ALL: Get all tasks
@app.get("/tasks", response_model=List[TaskResponse])
def get_all_tasks():
    return tasks_db

# 3. READ ONE: Get a single task by ID
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# 4. UPDATE: Modify an existing task by ID
@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updated_task: TaskSchema):
    for task in tasks_db:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["description"] = updated_task.description
            task["completed"] = updated_task.completed
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# 5. DELETE: Remove a task by ID
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    global tasks_db
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(index)
            return  # Status code 204 does not return content
    raise HTTPException(status_code=404, detail="Task not found")
