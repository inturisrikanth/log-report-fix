import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_success_criterion_1_report_format():
    """Success criterion 1: /app/report.json is valid JSON with exactly the required fields."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"

    report = load_report()

    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }, "report.json must contain exactly total_requests, unique_ips, and top_path"


def test_success_criterion_2_request_and_client_counts():
    """Success criterion 2: total_requests is 6 and unique_ips is 3."""
    report = load_report()

    assert report["total_requests"] == 6, "total_requests must be 6"
    assert report["unique_ips"] == 3, "unique_ips must be 3"


def test_success_criterion_3_top_path():
    """Success criterion 3: top_path is /index.html."""
    report = load_report()

    assert report["top_path"] == "/index.html", "top_path must be /index.html"