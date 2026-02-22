import math
import random
import datetime

# Using math module
num = 25
print("Square root of", num, "=", math.sqrt(num))
print("Value of pi =", math.pi)
print("Factorial of 5 =", math.factorial(5))

# Using random module
print("Random number between 1 and 10 =", random.randint(1, 10))
print("Random float between 0 and 1 =", random.random())
fruits = ["Apple", "Banana", "Cherry", "Mango"]
print("Random choice from list =", random.choice(fruits))

# Using datetime module
current_time = datetime.datetime.now()
print("Current Date & Time =", current_time)
print("Today's Date =", current_time.date())
print("Current Year =", current_time.year)

# Using built-in functions
numbers = [5, 3, 8, 1, 9]
print("Maximum value =", max(numbers))
print("Minimum value =", min(numbers))
print("Sum of numbers =", sum(numbers))
print("Length of list =", len(numbers))
