# Task-1
'''
def factorial(n):
    if n<2:
        return 1
    else:
        return n*(factorial(n-1))

result = factorial(5)
print('factorial of 5 is', result)
'''

# Task-2
import math
user_input = input("Enter a number:")
number = float(user_input)

if number <= 0:
    print("Enter a positive number")
else:
    square_root = math.sqrt(number)
    log_value = math.log(number)
    sine_number = math.sin(number)

print(f"Square root{number} is {square_root}")
print(f"Logarithm{number} is {log_value}")
print(f"Sine {number} is {sine_number}")