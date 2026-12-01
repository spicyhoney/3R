import pytest

from my_backend.process import celsius_to_fahrenheit, hello_world


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


@pytest.mark.parametrize(
    "celsius, expected",
    [(0, 32), (25, 77), (-40, -40), (-273.15, -459.67)],
)
def test_celsius_to_fahrenheit(celsius, expected):
    assert celsius_to_fahrenheit(celsius) == pytest.approx(expected)


@pytest.mark.parametrize(
    "celsius",
    [-273.16, float("nan"), float("inf"), float("-inf")],
    ids=["below-absolute-zero", "nan", "positive-infinity", "negative-infinity"],
)
def test_rejects_invalid_celsius(celsius):
    with pytest.raises(ValueError, match=r"finite and at least -273\.15"):
        celsius_to_fahrenheit(celsius)
