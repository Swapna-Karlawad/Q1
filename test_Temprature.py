from Tempreture import celsius_to_fahrenheit

def test_temperature():

    expected_output = (
        "Celsius: 0\n"
        "Fahrenheit: 32\n"
        "\n"
        "Celsius: 100\n"
        "Fahrenheit: 212\n"
        "\n"
        "Celsius: -40\n"
        "Fahrenheit: -40\n"
    )

    assert (
        f"Celsius: 0\nFahrenheit: {celsius_to_fahrenheit(0)}\n\n"
        f"Celsius: 100\nFahrenheit: {celsius_to_fahrenheit(100)}\n\n"
        f"Celsius: -40\nFahrenheit: {celsius_to_fahrenheit(-40)}\n"
    ) == expected_output
