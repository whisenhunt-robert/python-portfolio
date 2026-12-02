import random
num = random.randint(1, 100)
miss = 0
score = 0
print("Welcome to the Number Guessing Game! \nIt's simple, enter a number. If your guess is too high, I'll say Lower. \nIf it's too low, I'll say Higher.")
guess = int(input("\nLet's get started! I'm thinking of a number between 1 and 100, what is it? "))
while num != "Guess":
  if guess < num:
    print("Higher!")
    miss += 1
    guess = int(input("\nPlease enter another guess: "))
  elif guess > num:
    print("Lower!")
    miss += 1
    guess = int(input("\nPlease enter another guess: "))
  elif guess == num:
    print("You're correct! You get one point!")
    score += 1
    again = input("Do you want to keep playing? y/n: ")
    if again == "y":
        num = random.randint(1, 100)
        guess = int(input("\nI'm thinking of another number between 1 and 100, what is it? "))
    else:
        print("\nTotal times you guessed wrong:")
        print(miss)
        print("\nTotal points earned:")
        print(score)
        print("\nThanks for playing!")
        break