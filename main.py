celsius = float(input("Digite a temperatura em Celsius: "))
fahrenheit = (celsius * 1.8) + 32
print(f"Temperatura em Fahrenheit {fahrenheit:.1f} °F\n")

fahrenheit_in = float(input("Digite a temperatura em Fahrenheit: "))
celsius_out = (fahrenheit_in - 32) / 1.8
print(f"Temperatura em Celsiu: {celsius_out:.1} °C")