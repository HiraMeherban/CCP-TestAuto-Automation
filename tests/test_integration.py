
import requests
import time

BASE_URL = "https://api.testauto.app/api/v1"


def create_test_task(title):
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": title,
            "description": "Integration testing task",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )

    assert response.status_code == 201
    return response.json()["id"]


def test_create_and_read_task():
    title = f"Integration Create {int(time.time())}"

    task_id = create_test_task(title)

    response = requests.get(
        f"{BASE_URL}/tasks/{task_id}"
    )

    assert response.status_code == 200
    assert response.json()["title"] == title


def test_update_and_verify_task():
    task_id = create_test_task(
        f"Integration Update {int(time.time())}"
    )

    response = requests.put(
        f"{BASE_URL}/tasks/{task_id}",
        json={
            "title": "Updated Integration Task",
            "description": "Updated through integration test",
            "status": "IN_PROGRESS",
            "priority": "HIGH"
        }
    )

    assert response.status_code == 200

    verify_response = requests.get(
        f"{BASE_URL}/tasks/{task_id}"
    )

    assert verify_response.status_code == 200
    assert verify_response.json()["title"] == "Updated Integration Task"
    assert verify_response.json()["status"] == "IN_PROGRESS"


def test_delete_and_verify_task():
    task_id = create_test_task(
        f"Integration Delete {int(time.time())}"
    )

    delete_response = requests.delete(
        f"{BASE_URL}/tasks/{task_id}"
    )

    assert delete_response.status_code == 204

    verify_response = requests.get(
        f"{BASE_URL}/tasks/{task_id}"
    )

    assert verify_response.status_code == 404
