
#Sum of Digits:
while True:
    num = input("Enter a number: ")

    if num.isdigit():
        sum = 0
        for i in num:
            sum += int(i)
        print (f"{sum}")
        break
    else:
        print ("invalid input")



#Sum of Digits:

num = int (input("Enter a number with multiple digits: "))

sum = 0

while num > 0:
    digit = num % 10
    sum = sum + digit

    num = num // 10

print (f" sum of digits = {sum}")
