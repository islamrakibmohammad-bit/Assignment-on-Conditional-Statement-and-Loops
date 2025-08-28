# Quadrant Identifier in PYTHON:

while True:
    try:
        x = float(input("Enter the X cordinate of the point: "))
        y = float(input("Enter the Y coordinate of the point: "))
        print(f"the coordinate of the point is {(x,y)}")
        break
    except ValueError:
        print  (f"Error, please insert numbers only")

    

if x > 0 and y > 0:
    print(f"the point {(x,y)} is in 1st quadrant")
elif x < 0 and y > 0:
    print(f"the point {(x,y)} is in 2nd quadrant")
elif x < 0 and y < 0:
    print(f"the point {(x,y)} is in 3rd quadrant")
elif x > 0 and y < 0:
    print(f"the point {(x,y)} is in 4th quadrant")
else:
    print(f"the point {x,y} is in x or y exis or in origin")

