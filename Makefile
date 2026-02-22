PYTHON ?= python
PIP ?= pip

REPORTS_DIR ?= reports

.PHONY: install playwright lint fmt fmt-check test test-api test-ui test-smoke test-regression test-ui-smoke test-ui-regression report clean

install:
	$(PIP) install -r requirements.txt

playwright:
	playwright install

lint:
	ruff check .

fmt:
	ruff format .

fmt-check:
	ruff format --check .

test:
	pytest

test-api:
	pytest -m api

test-ui:
	pytest -m ui

test-smoke:
	pytest -m smoke

test-regression:
	pytest -m regression

test-ui-smoke:
	pytest -m "ui and smoke"

test-ui-regression:
	pytest -m "ui and regression"

report:
	mkdir -p $(REPORTS_DIR)
	pytest -m smoke --html=$(REPORTS_DIR)/smoke.html --self-contained-html
	pytest -m "api or ui" --html=$(REPORTS_DIR)/report.html --self-contained-html

clean:
	rm -rf $(REPORTS_DIR) playwright-report test-results .pytest_cache
