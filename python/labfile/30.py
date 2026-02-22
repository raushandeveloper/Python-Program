# Program to generate a dictionary with numbers and their squares

# Take input from the user
n = int(input("Enter a number: "))

# Generate the dictionary using dictionary comprehension
square_dict = {x: x * x for x in range(1, n + 1)}

# Display the result
print("Generated dictionary:", square_dict)
