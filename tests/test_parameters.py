
import pytest
import requests
import uuid

BASE_URL = "https://api.testauto.app/api/v1"
BASE_URL_V2 = "https://api.testauto.app/api/v2"


# PARAM-01: Valid task ID
def test_valid_path_parameter():
    response = requests.get(f"{BASE_URL}/tasks/1")
    assert response.status_code in [200, 404]


# PARAM-02: Non-existing task ID
def test_non_existing_path_parameter():
    response = requests.get(f"{BASE_URL}/tasks/999999999")
    assert response.status_code == 404


# PARAM-03: Invalid task ID format
def test_invalid_path_parameter():
    response = requests.get(f"{BASE_URL}/tasks/invalid-id")
    assert response.status_code != 200


# PARAM-04: Valid pagination parameters
@pytest.mark.parametrize("page,size", [
    (1, 5),
    (1, 10),
    (2, 5)
])
def test_valid_pagination_parameters(page, size):
    response = requests.get(
        f"{BASE_URL}/tasks",
        params={"page": page, "size": size}
    )
    assert response.status_code == 200


# PARAM-05: Search parameter
@pytest.mark.parametrize("search", [
    "Test",
    "Task",
    "CCP"
])
def test_search_parameter(search):
    response = requests.get(
        f"{BASE_URL}/tasks",
        params={"search": search}
    )
    assert response.status_code == 200


# PARAM-06: Invalid page parameter
def test_invalid_page_parameter():
    response = requests.get(
        f"{BASE_URL}/tasks",
        params={"page": -1}
    )
    assert response.status_code in [200, 400]


# PARAM-07: Valid JSON content type
def test_valid_content_type_header():
    response = requests.post(
        f"{BASE_URL}/tasks",
        headers={"Content-Type": "application/json"},
        json={
            "title": "Header Test " + str(uuid.uuid4()),
            "description": "Testing content type",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )
    assert response.status_code in [200, 201]


# PARAM-08: Missing authorization header in V2
def test_missing_authorization_header():
    response = requests.get(f"{BASE_URL_V2}/tasks")
    assert response.status_code == 401


# PARAM-09: Missing title in request body
def test_missing_title_parameter():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "description": "Task without title",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )
    assert response.status_code == 400


# PARAM-10: Empty title
def test_empty_title_parameter():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": "",
            "description": "Empty title test",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )
    assert response.status_code in [200, 201, 400]


# PARAM-11: Null title
def test_null_title_parameter():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": None,
            "description": "Null title test",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )
    assert response.status_code == 400


# PARAM-12: Very long title
def test_very_long_title_parameter():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": "A" * 1000,
            "description": "Long title test",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )
    assert response.status_code in [200, 201, 400]


# PARAM-13: Special characters in title
def test_special_characters_parameter():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": "Test @#$% & Special Characters " + str(uuid.uuid4()),
            "description": "Special characters test",
            "status": "TODO",
            "priority": "MEDIUM"
        }
    )
    assert response.status_code in [200, 201, 400]


# PARAM-14: Extra field in request body
def test_extra_field_parameter():
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": "Extra Field Test " + str(uuid.uuid4()),
            "description": "Testing extra field",
            "status": "TODO",
            "priority": "MEDIUM",
            "unexpectedField": "extra value"
        }
    )
    assert response.status_code in [200, 201, 400]
