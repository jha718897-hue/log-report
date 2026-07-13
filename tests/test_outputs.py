import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Expected values computed from environment/access.log:
# 6 request lines; 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5);
# /index.html is requested 3 times, more than any other path.


def _report():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_with_exact_keys():
    """Criterion 1: /app/report.json exists and is valid JSON whose keys are
    exactly total_requests, unique_ips, and top_path."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _report()
    assert isinstance(data, dict), "report must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests is an integer equal to the number of
    request lines in /app/access.log (6)."""
    value = _report()["total_requests"]
    assert isinstance(value, int) and not isinstance(value, bool)
    assert value == 6


def test_unique_ips():
    """Criterion 3: unique_ips is an integer equal to the number of distinct
    client IP addresses in the log (3)."""
    value = _report()["unique_ips"]
    assert isinstance(value, int) and not isinstance(value, bool)
    assert value == 3


def test_top_path():
    """Criterion 4: top_path is a string equal to the single most frequently
    requested path in the log (/index.html)."""
    value = _report()["top_path"]
    assert isinstance(value, str)
    assert value == "/index.html"
