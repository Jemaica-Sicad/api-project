from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Todo API", version="1.0.0")

# Data Models
class User(BaseModel):
    id: int
    name: str
    email: str

class UserCreate(BaseModel):
    name: str
    email: str

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    user_id: int
    created_at: str

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    user_id: int

# In-memory storage
users_db = {}
tasks_db = {}
user_id_counter = 1
task_id_counter = 1

# Health check endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to Todo API", "status": "running"}

# USER CRUD
@app.get("/users", response_model=List[User])
def get_users():
    """Get all users"""
    return list(users_db.values())

@app.post("/users", response_model=User)
def create_user(user: UserCreate):
    """Create a new user"""
    global user_id_counter
    new_user = User(id=user_id_counter, name=user.name, email=user.email)
    users_db[user_id_counter] = new_user
    user_id_counter += 1
    return new_user

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    """Get a specific user"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, user: UserCreate):
    """Update a user"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    updated_user = User(id=user_id, name=user.name, email=user.email)
    users_db[user_id] = updated_user
    return updated_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    """Delete a user"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]
    return {"message": f"User {user_id} deleted"}

# TASK CRUD
@app.get("/tasks", response_model=List[Task])
def get_tasks():
    """Get all tasks"""
    return list(tasks_db.values())

@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    """Create a new task"""
    global task_id_counter
    if task.user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    new_task = Task(
        id=task_id_counter,
        title=task.title,
        description=task.description,
        completed=False,
        user_id=task.user_id,
        created_at=datetime.now().isoformat()
    )
    tasks_db[task_id_counter] = new_task
    task_id_counter += 1
    return new_task

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    """Get a specific task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks_db[task_id]

@app.get("/users/{user_id}/tasks", response_model=List[Task])
def get_user_tasks(user_id: int):
    """Get all tasks for a user"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return [task for task in tasks_db.values() if task.user_id == user_id]

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskCreate):
    """Update a task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    existing_task = tasks_db[task_id]
    updated_task = Task(
        id=task_id,
        title=task.title,
        description=task.description,
        completed=existing_task.completed,
        user_id=task.user_id,
        created_at=existing_task.created_at
    )
    tasks_db[task_id] = updated_task
    return updated_task

@app.patch("/tasks/{task_id}/complete", response_model=Task)
def complete_task(task_id: int):
    """Mark task as completed"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    existing_task = tasks_db[task_id]
    updated_task = Task(
        id=task_id,
        title=existing_task.title,
        description=existing_task.description,
        completed=True,
        user_id=existing_task.user_id,
        created_at=existing_task.created_at
    )
    tasks_db[task_id] = updated_task
    return updated_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete a task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks_db[task_id]
    return {"message": f"Task {task_id} deleted"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
