
import requests
from playwright.sync_api import sync_playwright, expect


def test_create_task_ui():
    task_title = "CCP UI Automated Task"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto(
                "https://testauto.app/task-manager",
                wait_until="domcontentloaded"
            )

            add_button = page.get_by_role(
                "button",
                name="Add New Task"
            )
            expect(add_button).to_be_visible(timeout=15000)
            add_button.click()

            title_field = page.locator('input[name="title"]')
            expect(title_field).to_be_visible(timeout=15000)
            title_field.fill(task_title)

            description_field = page.locator(
                'textarea[name="description"]'
            )
            description_field.fill(
                "Task created using Playwright automation"
            )

            page.locator(
                'input[name="priority"][value="HIGH"]'
            ).check()

            page.locator(
                'select[name="status"]'
            ).select_option("TODO")

            page.locator(
                'input[name="labels"]'
            ).fill("CCP, automation")

            create_button = page.get_by_role(
                "button",
                name="Create Task"
            )
            create_button.click()

            response = requests.get(
                "https://api.testauto.app/api/v1/tasks",
                params={"search": task_title},
                timeout=30
            )

            assert response.status_code == 200
            assert task_title in str(response.json())

            print("UI task creation verified through API.")

        finally:
            browser.close()
