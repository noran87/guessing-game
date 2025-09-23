import random

# Basic version
number = random.randint(1, 9)

guess = None
while guess != number:
    guess_input = input("Guess a number between 1 and 9 (or type 'exit' to quit): ")
    if guess_input.lower() == "exit":
        print("Goodbye!")
        break

    try:
        guess = int(guess_input)
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("You got it! 🎉")
