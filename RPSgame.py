
import random

print("Welcome to Rock, Ppaer, and Scissors! ")
print("We will play 3 rounds, win 2 and you win all:D")
while True:
  user_score = 0
  computer_score = 0
  round_no = 1

  while user_score < 2 and computer_score < 2:
    print(f"This is round number: {round_no}")
    choices = ("rock", "paper", "scissors")
    computer_choice = random.choice(choices)
    user_choice = input("Choose rock, paper, or scissors: ")
    if user_choice not in choices:
      print("Invalid choice. Try agin, buddy!XD")
      continue
    print(f"the computer chose {computer_choice}")
    if user_choice == computer_choice:
       print("This a tie")

    elif (
      (user_choice == "rock" and computer_choice == "scissors") or
      (user_choice == "scissors" and computer_choice == "paper") or 
      (user_choice == "paper" and computer_choice == "rock")
    ):
      print("You win this round!:D")
      user_score += 1
    else:
      print("The computer wins this round!")
      computer_score +=1
      print(f"Score: You{user_score} - Computer{computer_score}")
      round_no +=1

  if user_score > computer_score:
   print("You have won the match!!!:D")
  else:
    print("The Computer won the match!XD")

  again = input("Wanna rematch? (enter '+' for yes, '-' for no.)  ")
  

  if again != "+":
    print("You know, very rarely this computer gets to play:(, so thanks for playing!")
    break
