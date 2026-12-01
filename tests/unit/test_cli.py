"""Unit tests for the CLI's handling of a conversion result."""

from unittest.mock import Mock

from my_backend.scripts import my_backend_script


def test_cli_prints_the_result_from_the_converter(monkeypatch, capsys):
    convert = Mock(return_value=77.5)
    monkeypatch.setattr(my_backend_script, "celsius_to_fahrenheit", convert)

    my_backend_script.my_backend_cli.callback(message=None, celsius=25.0)

    convert.assert_called_once_with(25.0)
    assert capsys.readouterr().out == "25 °C = 77.5 °F\n"
