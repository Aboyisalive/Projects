def celsius_to_fahrenheit(celsius):
    """Converts Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def wind_chill(temperature_f, wind_speed):
    """Calculates the wind chill based on temperature in Fahrenheit and wind speed in mph."""
    return 35.74 + (0.6215 * temperature_f) - 35.75 * (wind_speed ** 0.16) + 0.4275 * temperature_f * (wind_speed ** 0.16)

# Get user input for temperature
temp = float(input("Enter the temperature: "))
unit = input("Is this in Fahrenheit or Celsius (F/C)? ").strip().lower()

# Convert to Fahrenheit if necessary
if unit == 'c':
    temp = celsius_to_fahrenheit(temp)

# Print wind chill values for wind speeds from 5 to 60 mph
print("\nWind Chill Values:")
for wind_speed in range(5, 65, 5):
    chill = wind_chill(temp, wind_speed)
    print(f"At {wind_speed} mph: {chill:.2f}°F")
