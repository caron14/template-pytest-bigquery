from google.cloud import bigquery


def load_json(client, project, dataset, table, path):
    table_id = f"{project}.{dataset}.{table}"
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,
        autodetect=True,
        write_disposition="WRITE_TRUNCATE",
    )
    with open(path, "rb") as f:
        job = client.load_table_from_file(f, table_id, job_config=job_config)
    job.result()
    return table_id


def load_inputs(client, project, dataset, inputs):
    for item in inputs:
        load_json(client, project, dataset, item["table"], item["path"])


def run_sql(client, sql, maximum_bytes_billed=1_000_000_000):
    job_config = bigquery.QueryJobConfig(
        maximum_bytes_billed=maximum_bytes_billed,
    )
    job = client.query(sql, job_config=job_config)
    job.result()


def count_rows(client, project, dataset, table):
    sql = f"SELECT COUNT(*) AS cnt FROM `{project}.{dataset}.{table}`"
    rows = list(client.query(sql).result())
    return rows[0].cnt
