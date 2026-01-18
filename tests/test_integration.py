import pytest

from tests.cases import CASES
from tests.config import SQL_FILES, SQL_ORDER
from tests.helpers.bq import count_rows, load_inputs, run_sql
from tests.helpers.sql import load_sql_file

SQL_BLOCKS = {name: load_sql_file(SQL_FILES[name]) for name in SQL_ORDER}


@pytest.mark.parametrize("case", CASES)
def test_integration(case, bq_client, test_project, test_dataset):
    load_inputs(bq_client, test_project, test_dataset, case["inputs"])

    for sql_name in SQL_ORDER:
        sql = SQL_BLOCKS[sql_name].format(project=test_project, dataset=test_dataset)
        run_sql(bq_client, sql)

    expected = case["expected_counts"]["final_out"]
    actual = count_rows(bq_client, test_project, test_dataset, "final_out")
    assert actual == expected
