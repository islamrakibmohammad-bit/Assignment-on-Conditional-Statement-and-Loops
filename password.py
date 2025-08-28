# Possword




password = "Thikana5678"

i = 0

while i < 3:
    guess = str(input(("Enter your Password:  ")))

    if guess == password:
        print (f"unloked")
        break
    else:
        print(f"try again")

    i += 1

if i == 3:
    print(f"loked")

