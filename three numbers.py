# Python prograam for Largest among Three Numbers:

while True:
    try:
        a = float(input("Enter number a:"))
        b = float(input("Enter number b:"))
        c = float(input("Enter number c:"))
        break # break the loop if above condition is TRUE
    except ValueError:                  
        print(f"not a valid number, try again")
    
            
if a > b and a > c:
    print(f"a = {a} is the largest number among three")

elif b > c and b > a :
    print(f" b = {b} is Largest among three")
else:
    print(f"c= {c} is Largest among three")



