import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(
    r'^(\S+) \S+ \S+ \[[^\]]+\] '
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) HTTP/\d\.\d" \d+ \S+$'
)


def _parse_log():
    total = 0
    ips = set()
    paths = Counter()
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        m = REQUEST_RE.match(line)
        assert m, f"unexpected log line format: {line!r}"
        ips.add(m.group(1))
        paths[m.group(2)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    _load_report()


def test_report_has_required_keys():
    """Success criterion 2: report has total_requests, unique_ips, top_path keys."""
    report = _load_report()
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"missing key {key!r} in report.json"


def test_total_requests_matches_log():
    """Success criterion 3: total_requests equals the number of log lines."""
    expected_total, _, _ = _parse_log()
    report = _load_report()
    assert report["total_requests"] == expected_total


def test_unique_ips_matches_log():
    """Success criterion 4: unique_ips equals the number of distinct client IPs."""
    _, expected_unique_ips, _ = _parse_log()
    report = _load_report()
    assert report["unique_ips"] == expected_unique_ips


def test_top_path_matches_log():
    """Success criterion 5: top_path equals the most frequently requested path."""
    _, _, expected_top_path = _parse_log()
    report = _load_report()
    assert report["top_path"] == expected_top_path
