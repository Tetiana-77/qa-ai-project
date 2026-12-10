# AI Workflow Demo — AI-Native QA Repository

## 1. Project Overview

This project demonstrates the use of AI-assisted software testing and QA automation.

**Technology stack:**
- Python 3.11+
- pytest
- Flask
- requests
- Selenium
- Allure
- Ruff
- GitHub Actions
- Claude Code

## 2. AI Rules

The project uses `AGENTS.md` and specialized rules:

- `ui-selenium-pom.md` — Selenium Page Object Model, explicit waits and locator guidelines.
- `api-requests.md` — API testing standards using requests.
- `reporting-logging.md` — pytest fixtures, logging and Allure reporting.

## 3. AI Skills

Three specialized skills are configured:

- **Test Design:** equivalence partitioning, boundary value analysis and test scenario generation.
- **Failure Triage:** analyzes test failures and prepares structured bug reports.
- **BDD Gherkin:** converts requirements into Given/When/Then scenarios.

## 4. Custom Commands

The repository contains three custom commands:

- `/gen-test` — generates automated tests.
- `/review-qa` — reviews QA automation code.
- `/analyze-fail` — analyzes test failures.

## 5. Hooks

Three automated hooks are configured:

1. `block_secrets.py` — detects potential hardcoded secrets before file modifications.
2. `lint_and_check.py` — validates Python syntax, checks forbidden `time.sleep()` usage in UI tests and runs Ruff after file modifications.
3. `run_affected_tests.py` — identifies changed test files and executes them through pytest when the Stop hook runs.

## 6. Subagents

Two specialized agents are configured:

- **qa-reviewer:** reviews test quality, assertions, coverage and automation practices.
- **test-writer:** generates pytest API and UI tests from requirements.

## 7. Automated API Tests

The project includes six API tests:

| Test | Expected result |
|---|---|
| Health check | HTTP 200 |
| Get items | HTTP 200 |
| Get existing item | HTTP 200 |
| Get missing item | HTTP 404 |
| Create item | HTTP 201 |
| Create item with invalid data | HTTP 400 |

## 8. Test Execution

Command:

`pytest -v`

Verified result:

`6 passed in 0.34s`

## 9. Code Quality

The project uses Ruff for Python code quality checks.

Command:

`ruff check .`

Expected successful result:

`All checks passed!`

## 10. CI/CD

GitHub Actions workflow is configured in:

`.github/workflows/pytest.yml`

It performs:
- Python environment setup.
- Dependency installation.
- Ruff checks.
- pytest execution.
- Allure results artifact upload.

## 11. Allure Reporting

Test results can be generated using:

`pytest -v --alluredir=allure-results`

The generated results are stored in the `allure-results` directory.

## 12. Conclusion

This repository demonstrates an AI-assisted QA workflow combining automated API testing, reusable test design rules, specialized AI skills, custom commands, hooks, subagents and CI/CD automation.