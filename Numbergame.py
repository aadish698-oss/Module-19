import random
playing = True
number = str(random.randint(0,9))

print("Welcome to my game i wil gnerate a number 0-9 and you have to guess the digit")
print("The game end when you guess it correctly")
while playing:
    guess = input("Give me a guess :")
    if number == guess:
        print("You win!")
        print("The number was", number)
        break
    else:
        print("Your guess is wrong try again")