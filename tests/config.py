from pathlib import Path

# Optional overrides for SQL formatting and dataset lifecycle.
# Set to None to use the BigQuery client default project and a temporary dataset.
PROJECT_ID = "your_project_id"
DATASET_ID = "your_dataset_id"
DATASET_LOCATION = "US"

SQL_FILES = {
    "q1": Path("sql/q1.sql"),
    "q2": Path("sql/q2.sql"),
    "q3": Path("sql/q3.sql"),
    "final": Path("sql/final.sql"),
}

UNIT_SQLS = ["q1", "q2", "q3"]
SQL_ORDER = ["q1", "q2", "q3", "final"]
