import random
options=["Rock","Paper","Scissors"]
user_choice=input("Enter your choice:").capitalize()
computer_choice=random.choice(options)
print(f"Computer's choice:{computer_choice}")
if user_choice==computer_choice:
    print("Its a tie!")
    elif (
        (user_choice=="Rock" and computer_choice=="Scissors")
    or (user_choice == "Paper" and computer_choice == "Rock")
    or (user_choice == "Scissors" and computer_choice == "Paper"):
    print("Congratulations! You Win!")
elif user_choice in options:
    print("Computer Wins!")
else:
    print("Invalid input! Please enter Rock, Paper, or Scissors."))
