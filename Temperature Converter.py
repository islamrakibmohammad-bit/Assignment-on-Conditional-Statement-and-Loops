# Temperature Converter:

while True:
    try:
        temp = float(input("Enter the temperatuur in °C: "))
        break
    except ValueError:
        print (f"please Enter the temp in numbers")

if temp >= 0:
    print(f"the tmp in Fahrenheit is  {(temp * (9/5) + 32)}°")     #°F = (°C * 9/5) + 32
else:
    print(f"the temp in Kelvin is {temp + 273.15} ") # K = °C + 273.15
