
# Armstrong Number Checker:

print("\n")

n = int(input (" Enter a number in digits: "))

Number = n

power = len(str(n))

sum =0

while n > 0:
    digit = n % 10
    sum = (digit ** power) + sum

    n = n // 10

if sum == Number:
    print(f"{Number} is an Armstrong number")
else:
    print (f"it is not a Armstrong number")




# Armstrong Number Checker:
# a number that equals the sum of its own digits, each raised to the power of the total number of digits.


num = input (" \n Enter a number in digits: ")

power = len(str(num))

sum = 0

for i in str(num):
    sum += int(i) ** power

if sum == int(num):
    print(f"{num} is an Armstrong number")
else:
    print (f"it is not a Armstrong number")




