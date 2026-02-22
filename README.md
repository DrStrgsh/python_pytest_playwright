# Python QA Automation (API + UI)

Stack:

* Python **3.12.12**
* API tests: **pytest + httpx + pydantic (contracts)**
* UI tests: **Playwright (pytest-playwright)**
* Lint/format: **ruff**
* Reports: **pytest-html**

Targets:

* API: `https://dummyjson.com`
* UI: `https://www.saucedemo.com`

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Environment

Create `.env` (or export vars in CI):

```dotenv
API_BASE_URL=https://dummyjson.com
UI_BASE_URL=https://www.saucedemo.com
```

Notes:
* UI auth is handled via SauceDemo demo creds in fixtures (kept inside tests).

## Lint + format (ruff)

```bash
ruff check .
ruff format .
```

## Makefile commands

Use:

```bash
make <target>
```

Available targets:

* `install` — install Python dependencies from `requirements.txt`
* `playwright` — install Playwright browsers
* `lint` — run `ruff check .`
* `fmt` — run `ruff format .`
* `fmt-check` — check formatting without changing files
* `test` — run all tests
* `test-api` — run only API tests (`-m api`)
* `test-ui` — run only UI tests (`-m ui`)
* `test-smoke` — run smoke tests (`-m smoke`)
* `test-regression` — run regression tests (`-m regression`)
* `test-ui-smoke` — run UI smoke tests (`-m "ui and smoke"`)
* `test-ui-regression` — run UI regression tests (`-m "ui and regression"`)
* `report` — generate HTML smoke and full reports in `reports/`
* `clean` — remove generated test/report artifacts

## Running tests

Markers:

* `api` — API/integration tests
* `ui` — UI/E2E tests
* `smoke` — critical paths
* `regression` — everything non-smoke

### API

```bash
pytest -m api
```

### UI

```bash
pytest -m ui
```

### Smoke only

```bash
pytest -m smoke
```

### Regression only

```bash
pytest -m regression
```

### Example: UI smoke

```bash
pytest -m "ui and smoke"
```

## HTML reports (pytest-html)

```bash
mkdir -p reports
pytest -m smoke --html=reports/smoke.html --self-contained-html
pytest -m "api or ui" --html=reports/report.html --self-contained-html
```

## Project structure (high-level)

```text
.
├── README.md
├── pyproject.toml              # ruff
├── requirements.txt
├── pytest.ini                  # markers
├── .env.example
├── conftest.py
└── tests/
    ├── api/
    ├── contracts/
    │   └── api/
    ├── factories/
    ├── helpers/
    │   └── ui/
    └── ui/
        ├── auth/
        ├── cart/
        └── inventory/
```

## CI

* GitHub Actions runs:

  * `ruff check`
  * `pytest` with markers
  * uploads HTML reports + Playwright artifacts on failures
