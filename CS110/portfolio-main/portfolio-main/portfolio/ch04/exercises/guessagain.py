import random

number = random.randint(1, 1000) #chooses a random number between 1 and 1000
guesses = 0

while True:
    guess = int(input("Guess a number between 1 and 1000: "))
    guesses = guesses + 1

    if guess < number:
        print("Too low")
    elif guess > number:
        print("Too high")
    else:
        print("Correct! You guessed the correct number in", guesses, "guesses.")
        break

print("The correct number was", number, "and it took you", guesses, "guesses.")