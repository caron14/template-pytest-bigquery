import uuid

import pytest
from google.cloud import bigquery

from tests.config import DATASET_ID, DATASET_LOCATION, PROJECT_ID

@pytest.fixture(scope="session")
def bq_client():
    return bigquery.Client()


@pytest.fixture(scope="session")
def test_project(bq_client):
    return PROJECT_ID or bq_client.project


@pytest.fixture
def test_dataset(bq_client, test_project):
    if DATASET_ID:
        dataset_ref = bigquery.Dataset(f"{test_project}.{DATASET_ID}")
        dataset_ref.location = DATASET_LOCATION
        bq_client.create_dataset(dataset_ref, exists_ok=True)
        yield DATASET_ID
        return

    ds_id = f"tmp_test_{uuid.uuid4().hex[:8]}"
    dataset_ref = bigquery.Dataset(f"{test_project}.{ds_id}")
    dataset_ref.location = DATASET_LOCATION

    bq_client.create_dataset(dataset_ref, exists_ok=False)

    try:
        yield ds_id
    finally:
        bq_client.delete_dataset(
            dataset_ref,
            delete_contents=True,
            not_found_ok=True,
        )
