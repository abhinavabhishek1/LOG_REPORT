"""Verify /app/report.json against the fixed /app/access.log.

Expected values derived from the six request lines in access.log:
  - 6 request lines                          -> total_requests == 6
  - IPs {192.168.0.1, 192.168.0.2, 10.0.0.5} -> unique_ips == 3
  - /index.html requested 3x (most)          -> top_path == "/index.html"

Each test maps 1:1 to a numbered success criterion in instruction.md.
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object_with_expected_keys():
    """Criterion 1: /app/report.json exists and is a JSON object with exactly
    the keys total_requests, unique_ips, top_path."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected keys: {sorted(report.keys())}"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines (6)."""
    assert _load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the count of distinct client IPs (3)."""
    assert _load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path (/index.html)."""
    assert _load_report()["top_path"] == "/index.html"
