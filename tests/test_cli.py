from datetime import date, timedelta
from functools import partial
import subprocess
import sys

import pytest


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "roman_urdu", *args],
        capture_output=True,
        text=True,
        timeout=10,
    )


def test_booking_output():
    before = date.today()
    result = run_cli("kal shaam 7 baje appointment chahiye")
    after = date.today()
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    lines = result.stdout.splitlines()
    assert lines[:2] == [
        "intent: booking",
        "normalized: kal shaam 7 baje appointment chahiye",
    ]
    # The actual CLI resolves relative days using the current local date.
    # Allow either date if the subprocess happens to straddle midnight.
    assert lines[2] in {
        f"datetime: {day + timedelta(days=1)}T19:00:00"
        for day in (before, after)
    }
    assert lines[3:] == ["numbers: [7]"]


def test_fixed_date_output(monkeypatch, capsys):
    from roman_urdu import parse_message
    from roman_urdu import __main__ as cli

    monkeypatch.setattr(cli, "parse_message", partial(parse_message, today=date(2026, 12, 26)))
    assert cli.main(["kal shaam 7 baje appointment chahiye"]) == 0
    captured = capsys.readouterr()
    assert captured.err == ""
    assert captured.out.splitlines() == [
        "intent: booking",
        "normalized: kal shaam 7 baje appointment chahiye",
        "datetime: 2026-12-27T19:00:00",
        "numbers: [7]",
    ]


def test_no_datetime():
    result = run_cli("shukriya")
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [
        "intent: thanks",
        "normalized: shukriya",
        "datetime: None",
        "numbers: []",
    ]


@pytest.mark.parametrize("args", [(), ("   ",)])
def test_missing_message(args):
    result = run_cli(*args)
    assert result.returncode == 2
    assert result.stdout == ""
    assert "usage:" in result.stderr
    assert "message" in result.stderr


def test_help():
    result = run_cli("--help")
    assert result.returncode == 0
    assert "message" in result.stdout
    assert result.stderr == ""
