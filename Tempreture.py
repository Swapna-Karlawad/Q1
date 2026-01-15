def celsius_to_fahrenheit(celsius):
    result = (
        f"Temperature in Celsius: {celsius}\n"
        f"Temperature in Fahrenheit: {(celsius * 9 / 5) + 32}\n"
    )
    return result


if __name__ == "__main__":
    celsius = 25
    print(celsius_to_fahrenheit(celsius))
