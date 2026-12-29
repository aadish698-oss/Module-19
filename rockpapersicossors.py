import random
while True:
    user_action = input ("Enter a choice (rock,paper,scissors:)")
    possible_actions = ["rock","paper","scissors"]
    computer_action = random.choice(possible_actions)
    print(f"you chose {user_action}, computer chose {computer_action}")
    if user_action == computer_action:
        print(f"Both of you selected {user_action}")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors you win")
        else:
            print("Scissors cut paper you lose")
    elif user_action == "scissors":
            if computer_action == "paper":
                print("scissor cuts paper you win")
            else:
                    print("rock smashes scissors you lose")
    elif user_action == "paper":
            if computer_action == "rock":
                    print("paper covers rock you win")
            else:
                    print("scissor cuts paper you lose")
    play_again = input("play again? (y/n):")
    if play_again != "y":
          break
 


        
   

