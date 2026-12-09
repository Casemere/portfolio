import random

number = random.randint(1, 10) #chooses random number between 1 and 10

for i in range(3): #loops 3 times because of range(3)
    guess = int(input("Guess a number between 1 and 10: "))

    if guess < number:
        print("Too Low")
    elif guess > number:
        print("Too High")
    else:
        print("correct!")
        break #exits the loop if the guess is correct
else:
    print("Sorry, you've used all 3 guesses.") #prints this message if the loop completes without a break
