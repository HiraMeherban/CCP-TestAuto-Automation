# TestAuto.app Quality Assurance Project

## Project Overview
This project performs automated quality assurance testing
of the TestAuto.app web and API-based task management system.

## Tools
- Python
- Pytest
- Playwright
- Requests
- Pytest HTML
- Git and GitHub

## Test Coverage
- API Testing
- UI Functional Testing
- Parameter Testing
- Integration Testing

## Execution
Install dependencies:

    pip install -r requirements.txt

Run all tests:

    pytest tests -v -s

Generate HTML report:

    pytest tests -v -s --html=reports/final_report.html --self-contained-html

## Test Execution Results
Latest execution:
- Total tests: 37
- Passed: 36
- Failed: 1

## Known Defect
BUG-API-01: Invalid Task ID returns HTTP 500
instead of the expected HTTP 400 response.

## Project Structure
- tests/: Automated test cases
- test_data/: Test data
- pages/: Page-related files
- reports/: HTML test reports
- screenshots/: Testing evidence
- requirements.txt: Dependencies
