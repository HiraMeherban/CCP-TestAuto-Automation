
import time
import requests
from playwright.sync_api import sync_playwright, expect


def test_create_task_ui():
    task_title = "CCP UI Automated Task"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(
            "https://testauto.app/task-manager",
            wait_until="domcontentloaded"
        )

        page.get_by_role(
            "button",
            name="Add New Task"
        ).click()

        page.locator('input[name="title"]').fill(task_title)

        page.locator(
            "textarea[placeholder='Enter task description']"
        ).fill("Task created using Playwright automation")

        page.locator(
            'input[name="priority"][value="HIGH"]'
        ).check()

        page.locator(
            'select[name="status"]'
        ).select_option("TODO")

        page.locator(
            'input[name="labels"]'
        ).fill("CCP, automation")

        page.get_by_role(
            "button",
            name="Create Task"
        ).click()

        time.sleep(3)

        response = requests.get(
            "https://api.testauto.app/api/v1/tasks",
            params={"search": task_title}
        )

        assert response.status_code == 200

        data = response.json()
        assert task_title in str(data)

        print("UI task creation verified through API.")

        browser.close()
