# Age Classifier: in Python

while True:
    try:
        age = float(input("How old are you ? \n"
                         "Answer: "))
        
        if age < 0:
            print (f"age cannot be negative, give a valid number")
            continue  # ask again
        break  # valid age entered, exit loop
        
        
    except ValueError:
        print(f"Enter your age as a valid number please")
    
        print (f'your age is {age}')

if 0 <= age <= 1:
    print("You are an infant")
elif 1 <= age <= 3:
    print("You are a toddler")
elif 3 <= age <= 12:
    print("You are a child")
elif 12 <= age <= 19:
    print("You are a teenager")
else:
    print("You are an adult")
    



