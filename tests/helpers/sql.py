from pathlib import Path


def load_sql_file(path):
    return Path(path).read_text().strip()
