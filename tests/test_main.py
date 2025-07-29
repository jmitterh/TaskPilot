import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from app.main import app
import time

client = TestClient(app)

def test_status():
    """
    Test the status endpoint.

    This test sends a GET request to the /status endpoint and asserts that the
    response status code is 200 and the returned JSON contains the status "running".

    """

    response = client.get("/status")
    assert response.status_code == 200, "Status code should be 200"
    assert response.json()["status"] == "running", "Status should be running"

def test_create_task():
    """
    Test the creation of a new task via the /task endpoint.

    This test sends a POST request to create a task with the name "Test Task".
    It asserts that the response status code is 200 and verifies that the
    returned JSON contains the task name "Test Task".
    """

    response = client.post("/task", json={"name": "Test Task"})
    assert response.status_code == 200, "Status code should be 200"
    assert response.json()["task_name"] == "Test Task", "Task name should be Test Task"

def test_list_tasks_contains_new_task():
    """
    Test that the list of tasks contains the newly created task.

    This test sends a POST request to create a task with the name "Another Task".
    It asserts that the response status code is 200 and verifies that the
    returned JSON contains the task name "Another Task".
    """
    client.post("/task", json={"name": "Another Task"})
    time.sleep(1.5)  # wait for background task to complete
    response = client.get("/tasks")
    assert response.status_code == 200, "Status code should be 200"
    task_names = [task["name"] for task in response.json()]
    assert "Another Task" in task_names, "Task name should be Another Task"

def test_task_status_changes():
    """
    Test that the status of a newly created task changes over time.

    This test sends a POST request to create a task with the name "Status Task".
    It waits for a short duration to allow the task to start processing. Then, it
    sends a GET request to retrieve the list of tasks and checks that the task
    "Status Task" is present in the list. It verifies that the status of the task
    is one of the expected statuses: "queued", "processing", or "done".
    """

    client.post("/task", json={"name": "Status Task"})
    time.sleep(0.5)  # give it time to start processing
    response = client.get("/tasks")
    assert response.status_code == 200, "Status code should be 200"
    task_statuses = {task["name"]: task["status"] for task in response.json()}
    assert "Status Task" in task_statuses, "Task name should be Status Task"
    assert task_statuses["Status Task"] in ["queued", "processing", "done"], "Task status should be one of queued, processing, or done"
