import random
num = random.randint(1, 100)
print("Guess the number between 1 and 100")
value = 0
c=1
while value != num:
    value = int(input("Enter number: "))

    if value < num:
        print("Number is too small.")
        c=c+1
    elif value > num:
        print("Number is too big.")
        c=c+1
    else:
        print("You guessed the correct number!")
        print(c)