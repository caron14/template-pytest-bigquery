import pytest

from tests.cases import CASES
from tests.config import SQL_FILES, UNIT_SQLS
from tests.helpers.bq import count_rows, load_inputs, run_sql
from tests.helpers.sql import load_sql_file

SQL_BLOCKS = {name: load_sql_file(SQL_FILES[name]) for name in UNIT_SQLS}


@pytest.mark.parametrize("case", CASES)
@pytest.mark.parametrize("sql_name", UNIT_SQLS)
def test_unit_sql(case, sql_name, bq_client, test_project, test_dataset):
    load_inputs(bq_client, test_project, test_dataset, case["inputs"])

    sql = SQL_BLOCKS[sql_name].format(project=test_project, dataset=test_dataset)
    run_sql(bq_client, sql)

    out_table = f"{sql_name}_out"
    expected = case["expected_counts"][out_table]
    actual = count_rows(bq_client, test_project, test_dataset, out_table)
    assert actual == expected
