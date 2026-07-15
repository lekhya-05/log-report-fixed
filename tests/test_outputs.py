import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open() as report_file:
        return json.load(report_file)


def test_findings_are_saved_for_review():
    """Verifies instruction.md criterion: save a JSON report at /app/report.json."""
    assert REPORT_PATH.exists(), "no saved findings report exists"


def test_request_count_is_summarized():
    """Verifies instruction.md criterion: report the total number of log entries."""
    report = load_report()
    assert report.get("total_requests") == 6


def test_clients_involved_are_summarized():
    """Verifies instruction.md criterion: report the number of distinct client IP addresses."""
    report = load_report()
    assert report.get("unique_ips") == 3


def test_popular_pages_are_summarized():
    """Verifies instruction.md criterion: report the most-requested request path."""
    report = load_report()
    assert report.get("top_path") == "/index.html"
