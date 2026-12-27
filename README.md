# TestAuto.app Quality Assurance Project

## 1. Project Overview

This project performs end-to-end quality assurance testing of the TestAuto.app web and API-based task management system.

The project covers test planning, UI testing, API testing, parameter testing, integration testing, automation, defect reporting, and final test execution.

## 2. Tools and Technologies

- Python 3.15
- Pytest
- Playwright
- Requests
- Pytest HTML
- Git and GitHub
- TestAuto.app

## 3. Test Coverage

- UI Functional Testing
- API Testing
- Parameter Testing
- Integration Testing
- Data-Driven Testing
- Automated Test Execution

## 4. Project Structure

- tests/: Automated test cases
- test_data/: Test data for data-driven testing
- pages/: Page-related files
- reports/: HTML test reports
- screenshots/: Testing screenshots and evidence
- requirements.txt: Project dependencies
- README.md: Project documentation

## 5. Test Execution

Install dependencies:

    pip install -r requirements.txt

Run all tests:

    pytest tests -v -s

Generate HTML report:

    pytest tests -v -s --html=reports/final_report.html --self-contained-html

## 6. Final Test Execution Results

Total Test Cases: 40

Passed: 39

Failed: 1

Pass Rate: 97.5%

The UI, API, parameter, integration, and data-driven test cases were executed.

## 7. Defect Report

**Defect ID:** BUG-API-01

**Title:** Invalid Task ID Returns HTTP 500 Instead of HTTP 400

**Module:** Task API

**Expected Result:** The API should return HTTP 400 Bad Request for an invalid task ID format.

**Actual Result:** The API returns HTTP 500 Internal Server Error.

**Severity:** Medium

**Status:** Open

## 8. Test Report

The final HTML test report is available at:

reports/final_report.html

## 9. Conclusion

The automated testing process successfully executed 40 test cases. A total of 39 test cases passed, while one API test revealed a defect related to invalid task ID handling.

The project demonstrates UI automation, API validation, parameter testing, integration testing, and data-driven testing using Python, Pytest, Playwright, and Requests.