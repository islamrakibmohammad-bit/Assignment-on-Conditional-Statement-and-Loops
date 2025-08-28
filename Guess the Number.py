
import random

num = random.randint(1, 10)

print(f"\n Our number is {num} \n ")

guess = int(input("guess a number: "))

while guess != num:
    if guess > num :
        print(f" too high")
        
    elif guess < num:
        print(f'too low')
        
    guess =     int(input (" guess the number again: "))

print (f" Correct, Our number was {num}")


    


