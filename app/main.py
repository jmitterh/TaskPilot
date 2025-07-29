from fastapi import FastAPI, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

from app.models import TaskCreate
from app.core import Task, TaskManager

import asyncio

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or ["http://localhost:8000"] for stricter rules
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

manager: TaskManager = TaskManager()

@app.get("/")
def get_home():
    return FileResponse("static/index.html")

@app.get("/status")
async def status():
    await asyncio.sleep(1)  # Non-blocking simulated delay
    return {"status": "running"}

@app.post("/task")
def create_task(task_data: TaskCreate, background_tasks: BackgroundTasks):
    """
    This endpoint receives a TaskCreate object and creates a Task object with the
    same name. It then adds the Task to the TaskManager and starts a worker thread
    to process the task. The response is a JSON with a message and the name of the
    task.
    """
    task = Task(name=task_data.name)
    manager.add_task(task)
    background_tasks.add_task(task.process)  # runs in the background
    return {"message": "Task received", "task_name": task.name}

@app.get("/tasks")
def list_tasks():
    """
    This endpoint returns a list of tasks in the TaskManager, each represented as
    a dictionary with two keys: "name" and "status".

    The response is a JSON list of these dictionaries, eg:
    [{"name": "task1", "status": "pending"}, {"name": "task2", "status": "running"}]
    """
    return [{"name": t.name, "status": t.status} for t in manager.get_tasks()]

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
    '''
    Best Practice:
    uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
    Proper async support

    -Clean imports
    -Reloading on file changes
    -A reliable HTTP server
    '''
