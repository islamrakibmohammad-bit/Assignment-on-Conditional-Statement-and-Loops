# BMI Calculator:

while True:
    try:
        height = float(input("Enter your height in meters: "))
        weight = float(input("Enter your weight in kg: "))

        if height <= 0 or weight <= 0 :
            print (f"invalid numbers, try again")
            continue
        break
    except ValueError:
        print (f"Enter the values in numbers")


BMI = weight / (height ** 2)

print(f" your BMI is: {BMI}")

if BMI < 18.5 :
    print (f"you are Underweight")
elif 18.5 <= BMI <= 24.9:
    print(f" your weight is Normal")
elif 25 <= BMI <= 29.9:
    print (f" you are overweight ")
else:
    print (f"You are obese")

