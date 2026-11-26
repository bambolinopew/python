import random
secret_number= random.randint(1,20)
guess= int(input("Guess a number between 1 and 20:"))
if guess== secret_number:
    print("Correct Guess!")
else:
    print("Wrong Guess!")
    print(f"The correct number was {secret_number}")
