
import json
from pathlib import Path

import pytest
import requests

BASE_URL = "https://api.testauto.app/api/v1"

DATA_FILE = (
    Path(__file__).parent.parent
    / "test_data"
    / "test_data.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    test_data = json.load(file)


@pytest.mark.parametrize("task", test_data)
def test_create_task_with_multiple_data_sets(task):

    response = requests.post(
        f"{BASE_URL}/tasks",
        json=task,
        timeout=30
    )

    print("Task:", task["title"])
    print("Status:", response.status_code)

    assert response.status_code in [200, 201]

    response_data = response.json()

    assert response_data["title"] == task["title"]
