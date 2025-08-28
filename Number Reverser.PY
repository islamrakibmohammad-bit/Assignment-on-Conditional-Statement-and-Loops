
# Number Reverser:

while True:

    num = input("Enter a number in digits: ")
    if num.isdigit():
        reverse = num[::-1]         # slicing string
        print (f" reverse of num is {reverse}")

        break
    else:
        print (f"invalid input")


#Number Reverser:

num = 45978

reverse = 0

while num > 0:

    digit = num % 10
    reverse = reverse * 10 + digit

    num = num // 10

print (f"reversed number: {reverse}")






