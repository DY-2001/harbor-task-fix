import json
from pathlib import Path

def load():
    return json.loads(Path("/app/report.json").read_text())

def test_report_exists():
    assert Path("/app/report.json").exists()

def test_schema():
    report = load()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }