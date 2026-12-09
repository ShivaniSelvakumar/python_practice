import random

low = 1
high = 100

while True:
    term = random.randint(low, high)

    print("My guess is:", term)
    choice = input("Too high (H), Too low (L), Correct (C): ")

    if choice.upper() == 'H':
        high = term-1
        

    elif choice.upper() == 'L':
        low = term+1
        

    elif choice.upper() == 'C':
        print("I guessed it!")
        break