"""Integration tests for the installed my_backend command."""

import subprocess


def test_command_prints_the_temperature():
    result = subprocess.run(
        ["my_backend", "--celsius", "25"],
        capture_output=True,
        check=True,
        text=True,
        timeout=10,
    )
    assert result.stdout.strip() == "25 °C = 77 °F"


def test_command_rejects_temperature_below_absolute_zero():
    result = subprocess.run(
        ["my_backend", "--celsius", "-273.16"],
        capture_output=True,
        check=False,
        text=True,
        timeout=10,
    )
    assert result.returncode == 2
    assert "Celsius must be finite and at least -273.15" in result.stderr
