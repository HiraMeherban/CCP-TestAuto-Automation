
import requests

BASE_URL = "https://api.testauto.app/api/v1"


def test_get_tasks():
    response = requests.get(f"{BASE_URL}/tasks")
    assert response.status_code == 200


def test_get_task_summary():
    response = requests.get(f"{BASE_URL}/tasks/summary")
    assert response.status_code == 200


def test_get_non_existing_task():
    response = requests.get(f"{BASE_URL}/tasks/999999999")
    assert response.status_code == 404


def test_create_task():
    payload = {
        "title": "CCP Automated Test Task",
        "description": "Created through pytest automation",
        "status": "TODO",
        "priority": "MEDIUM"
    }

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=payload
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code in [200, 201]
    assert response.json()["title"] == payload["title"]
def test_get_tasks_by_status():
    response = requests.get(
        f"{BASE_URL}/tasks",
        params={"status": "TODO"}
    )
    assert response.status_code == 200


def test_get_tasks_by_priority():
    response = requests.get(
        f"{BASE_URL}/tasks",
        params={"priority": "HIGH"}
    )
    assert response.status_code == 200


def test_get_tasks_pagination():
    response = requests.get(
        f"{BASE_URL}/tasks",
        params={"page": 1, "size": 5}
    )
    assert response.status_code == 200


def test_create_task_without_title():
    payload = {
        "description": "Task without title",
        "status": "TODO",
        "priority": "MEDIUM"
    }

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=payload
    )

    assert response.status_code == 400
def test_get_task_with_valid_id():
    create_payload = {
        "title": "Task for GET by ID",
        "description": "Testing GET task by ID",
        "status": "TODO",
        "priority": "MEDIUM"
    }

    create_response = requests.post(
        f"{BASE_URL}/tasks",
        json=create_payload
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["id"]

    response = requests.get(f"{BASE_URL}/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id


def test_update_task():
    create_payload = {
        "title": "Task Before Update",
        "description": "Testing task update",
        "status": "TODO",
        "priority": "MEDIUM"
    }

    create_response = requests.post(
        f"{BASE_URL}/tasks",
        json=create_payload
    )

    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    update_payload = {
        "title": "Task After Update",
        "description": "Updated task description",
        "status": "IN_PROGRESS",
        "priority": "HIGH"
    }

    response = requests.put(
        f"{BASE_URL}/tasks/{task_id}",
        json=update_payload
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Task After Update"


def test_delete_task():
    create_payload = {
        "title": "Task for Delete",
        "description": "Testing task deletion",
        "status": "TODO",
        "priority": "LOW"
    }

    create_response = requests.post(
        f"{BASE_URL}/tasks",
        json=create_payload
    )

    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    response = requests.delete(f"{BASE_URL}/tasks/{task_id}")

    assert response.status_code == 204


def test_get_deleted_task():
    create_payload = {
        "title": "Task to Delete and Verify",
        "description": "Testing deleted task",
        "status": "TODO",
        "priority": "LOW"
    }

    create_response = requests.post(
        f"{BASE_URL}/tasks",
        json=create_payload
    )

    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    delete_response = requests.delete(
        f"{BASE_URL}/tasks/{task_id}"
    )

    assert delete_response.status_code == 204

    response = requests.get(f"{BASE_URL}/tasks/{task_id}")

    assert response.status_code == 404
def test_create_task_with_invalid_status():
    payload = {
        "title": "Invalid Status Test",
        "description": "Testing invalid status",
        "status": "INVALID_STATUS",
        "priority": "MEDIUM"
    }

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=payload
    )

    assert response.status_code == 400


def test_create_task_with_invalid_priority():
    payload = {
        "title": "Invalid Priority Test",
        "description": "Testing invalid priority",
        "status": "TODO",
        "priority": "INVALID_PRIORITY"
    }

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=payload
    )

    assert response.status_code == 400


def test_get_task_with_invalid_id_format():
    response = requests.get(
        f"{BASE_URL}/tasks/invalid-id"
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 400