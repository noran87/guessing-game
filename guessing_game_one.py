#import the random module to generate random numbers
import random

#generate a random number between 1 and 9
num = random.randint(1,9)
guess = None

#initialize a counter to track the number of guessses
guesses = 0

#start the guessing loop
while guess != num:
    #Ask the user for input
    guess = input("Guess a number between 1 and 9 OR type 'exit' to quit:")

    #Allow the user to exit the game 
    if guess.lower() == 'exit':
        print('goodbye!')
        break
    
    #convert the input from string to integer
    guess = int(guess)
    #Add one to the guess counter
    guesses += 1

    #compare the guess to the random number
    if guess == num:
        print(f'the number is {num}, your guess is right!')
    elif guess < num:
        print(f'the number is {num}, your guess is too low')
    else:
        print(f'the number is {num}, your guess is too high!')
    
    
print(f'the number of guesses: {guesses}')        
