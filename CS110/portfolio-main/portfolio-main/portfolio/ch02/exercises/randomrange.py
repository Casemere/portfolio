import random

input("Press Enter to generate a random number between 1 and 10: ")
random_number = random.randint(1, 10)
print(f"Your random number is: {random_number}")

def main():
    low = int(input("Enter the lowest number: "))
    high = int(input("Enter the highest number: "))
    num_numbers = int(input("Enter the number of random numbers to generate: "))

    for i in range(num_numbers):
        random_number = random.randint(low, high)

        print(f"Random Number {i + 1} is: {random_number}")

main()