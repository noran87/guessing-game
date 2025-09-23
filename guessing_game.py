import random


num = random.randint(1,9)
guess = None
guesses = 0

while guess != num:
    guess = input("Guess a number between 1 and 9 OR type 'exit' to quit:")
    if guess.lower() == 'exit':
        print('goodbye!')
        break
    
    try:
        guess = int(guess)
    except ValueError:
        print('Enter a valid integer.')       
        continue 
    
    guesses += 1
    
    if guess == num:
        print(f'the number is {num}, your guess is right!')
    elif guess < num:
        print(f'the number is {num}, your guess is too low')
    else:
        print(f'the number is {num}, your guess is too high!')
    
    
print(f'the number of guesses: {guesses}')        