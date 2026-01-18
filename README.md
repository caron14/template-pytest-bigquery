# template-pytest-bigquery

Template repository for validating anomaly-detection SQL with Pytest on BigQuery. Each SQL lives in its own file, inputs are provided as case-specific newline-delimited JSON, and tests assert row counts on output tables.

## Features

- Designed for running directly on BigQuery (no local emulation)
- One SQL file per query with `{project}` and `{dataset}` placeholders
- Case-driven inputs and expected row counts
- Separate unit and integration tests

## Repository Layout

- `sql/`: Anomaly detection SQL files
  - `q1.sql` – Detects missing required fields (`id`, `user_id`, `event_ts` being NULL)
  - `q2.sql` – Detects negative values (`value < 0`)
  - `q3.sql` – Detects duplicate IDs
  - `final.sql` – Combines results from q1, q2, and q3
- `tests/`: Pytest tests and helpers
- `tests/data/`: Case input JSON files

## Prerequisites

- Python 3.11+
- Access to BigQuery
- Credentials provided via `GOOGLE_APPLICATION_CREDENTIALS`
- Dataset location is fixed to `US`

## Setup

Dependencies are defined in `pyproject.toml`. Use `pip` or `uv` based on your environment.

** pip **
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

** uv **
```bash
uv sync
source .venv/bin/activate
```

## Quick Start

```bash
git clone <repository-url>
cd template-pytest-bigquery
uv sync
source .venv/bin/activate
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
pytest
```

## Usage

### 1. Add or edit SQL

Place one query per file under `sql/`. Use the `{project}.{dataset}` placeholder.

```sql
CREATE OR REPLACE TABLE `{project}.{dataset}.q1_out` AS
SELECT ...
FROM `{project}.{dataset}.input_table`;
```

### 2. Configure project/dataset (optional)

Set `PROJECT_ID` and `DATASET_ID` in `tests/config.py` to fix the target project or dataset. When `DATASET_ID` is `None`, tests create a temporary dataset per test and delete it on teardown.

### 3. Add test cases

- Create `tests/data/<case_id>/input_table.json`
- Add expected counts to `tests/cases.py`

Inputs are newline-delimited JSON:

```json
{"id":1,"user_id":10,"event_ts":"2025-01-01T00:00:00Z","value":100,"status":"ok"}
{"id":2,"user_id":null,"event_ts":"2025-01-01T01:00:00Z","value":50,"status":"warning"}
```

### 4. Run tests

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
pytest
```

## What the tests do

- `tests/test_unit.py`
  - Runs each SQL and asserts row counts for the corresponding output table
- `tests/test_integration.py`
  - Runs `q1 -> q2 -> q3 -> final` and asserts row count in `final_out`

## Customization

- Add SQL files: update `tests/config.py` (`SQL_FILES`, `SQL_ORDER`)
- Add unit targets: update `tests/config.py` (`UNIT_SQLS`)
- Add input tables: update `tests/cases.py` (`inputs`)

## Notes

- Tests execute on BigQuery.
- Each test creates a temporary dataset and deletes it on teardown.
