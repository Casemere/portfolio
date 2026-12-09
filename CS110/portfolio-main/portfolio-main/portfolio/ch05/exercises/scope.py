def multiply(x, y):
    result_val = 0

    for i in range(y):
        result_val += x
    return result_val

def exponent_power(number, power):
    result_val = 1
    for i in range(power):
        result_val = multiply(result_val, number) #calls multiply function
    return result_val

def square(number):
    return multiply(number, number)

print(multiply(3, 4))
print(exponent_power(2, 3))
print(square(5))