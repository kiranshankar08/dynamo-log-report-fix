import json
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_stats():
    """Independently recompute expected stats using a different parsing
    approach than solution/solve.py (quote-splitting instead of regex) to
    avoid mirroring any bug the reference solution might contain."""
    total = 0
    ip_counter = Counter()
    status_counter = Counter()
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            parts = line.split('"')
            if len(parts) < 3:
                continue
            before = parts[0].split()
            if not before:
                continue
            ip = before[0]
            after = parts[2].split()
            status = after[0] if after else None
            ip_counter[ip] += 1
            if status:
                status_counter[status] += 1
    status_counts = {
        "200": status_counter.get("200", 0),
        "404": status_counter.get("404", 0),
        "500": status_counter.get("500", 0),
    }
    top_ips = [{"ip": ip, "count": count} for ip, count in ip_counter.most_common(3)]
    return total, status_counts, top_ips


def test_report_exists():
    """Success criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    json.loads(REPORT_PATH.read_text())


def test_total_requests():
    """Success criterion 2: total_requests matches the actual request count."""
    expected_total, _, _ = _expected_stats()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {report.get('total_requests')}"
    )


def test_status_counts():
    """Success criterion 3: status_counts matches actual 200/404/500 counts."""
    _, expected_status, _ = _expected_stats()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("status_counts") == expected_status, (
        f"expected status_counts={expected_status}, got {report.get('status_counts')}"
    )


def test_top_ips():
    """Success criterion 4: top_ips matches the top 3 IPs by request count."""
    _, _, expected_top_ips = _expected_stats()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("top_ips") == expected_top_ips, (
        f"expected top_ips={expected_top_ips}, got {report.get('top_ips')}"
    )