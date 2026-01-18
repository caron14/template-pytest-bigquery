from pathlib import Path

DATA_ROOT = Path(__file__).resolve().parent / "data"

CASES = [
    {
        "case_id": "case_001",
        "inputs": [
            {
                "table": "input_table",
                "path": DATA_ROOT / "case_001/input_table.json",
            },
        ],
        "expected_counts": {
            "q1_out": 1,
            "q2_out": 0,
            "q3_out": 0,
            "final_out": 1,
        },
    },
    {
        "case_id": "case_002",
        "inputs": [
            {
                "table": "input_table",
                "path": DATA_ROOT / "case_002/input_table.json",
            },
        ],
        "expected_counts": {
            "q1_out": 0,
            "q2_out": 1,
            "q3_out": 0,
            "final_out": 1,
        },
    },
    {
        "case_id": "case_003",
        "inputs": [
            {
                "table": "input_table",
                "path": DATA_ROOT / "case_003/input_table.json",
            },
        ],
        "expected_counts": {
            "q1_out": 0,
            "q2_out": 0,
            "q3_out": 0,
            "final_out": 0,
        },
    },
]
