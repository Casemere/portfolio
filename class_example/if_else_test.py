temperature = int(input("Enter the temperature: "))

if temperature > 80:
    print("Hot")
elif temperature <= 80 and temperature >= 50:
    print("Warm")
else:
    print("Cold")

age = int(input("Enter your age: "))
if age >= 18:
    license = input("Do you have a driver's license? Y/N: ")
    if license == "Y":
        print("You are eligible to drive.")
    elif license == "N":
        print("You are not eligible to drive.")
    else:
        print("Invalid input. Please enter Y or N.")
elif age < 18:
    print("You are not old enough to drive.")
else:
    print("Invalid input. Please enter a valid age.")

numb = (int(input("Enter a whole number: ")))
if numb < 0:
    print("The number is negative.")
elif numb >= 0 and numb % 2 == 0: # %2 == 0 means that it will divide number by 2 and if there is no remainder (equal to zero) then it is an even number.
    print("The number is even and positive.")  
else:
    print("The number is odd and positive.")



