# AI-Native QA Repository

**AI-assisted Software Testing and QA Automation Project**

## About the Project

This repository demonstrates an AI-assisted QA automation workflow using Python, pytest, Flask, requests, Selenium, Allure, Ruff and GitHub Actions.

The project combines traditional automated testing with AI-powered development practices.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pytest | Automated testing |
| Flask | Demo REST API |
| requests | API testing |
| Selenium | UI automation |
| Allure | Test reporting |
| Ruff | Code quality and linting |
| GitHub Actions | CI/CD |
| Claude Code | AI-assisted QA workflow |

## Project Structure

```text
qa-ai-project/
├── .claude/
│   ├── agents/
│   │   ├── qa-reviewer.md
│   │   └── test-writer.md
│   ├── commands/
│   ├── hooks/
│   ├── rules/
│   ├── skills/
│   └── settings.json
├── .github/
│   └── workflows/
│       └── pytest.yml
├── app/
│   └── api.py
├── pages/
│   └── base_page.py
├── tests/
│   ├── api/
│   │   └── test_items_api.py
│   └── conftest.py
├── AI_WORKFLOW_DEMO.md
├── AGENTS.md
├── README.md
├── requirements.txt
└── pyproject.toml
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd qa-ai-project
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run all automated tests:

```bash
pytest -v
```

Generate Allure results:

```bash
pytest -v --alluredir=allure-results
```

Run Ruff:

```bash
ruff check .
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/items` | Get all items |
| GET | `/items/{id}` | Get item by ID |
| POST | `/items` | Create a new item |

Start the Flask API:

```bash
python -m app.api
```

## Automated Test Coverage

The project currently contains six API tests:

- Health check validation.
- Retrieving all items.
- Retrieving an existing item.
- Handling a missing item.
- Creating a new item.
- Validating incorrect input data.

### Latest Local Test Result

```text
6 passed
```

## AI-Native QA Features

### Rules
- UI Selenium and Page Object Model rules.
- API testing rules.
- Reporting and logging rules.

### Skills
- Test Design.
- Failure Triage.
- BDD Gherkin.

### Custom Commands
- `/gen-test`
- `/review-qa`
- `/analyze-fail`

### Hooks
- Secret detection.
- Python syntax and Ruff validation.
- Automatic execution of affected tests.

### Subagents
- QA Reviewer.
- Test Writer.

### CI/CD
GitHub Actions workflow automatically installs dependencies, runs Ruff and pytest, and uploads Allure results.

## Allure Reporting

Test results are saved in the `allure-results` directory.

If Allure CLI is installed, open the report with:

```bash
all