# Program to add a new key-value pair to an existing dictionary

# Existing dictionary
my_dict = {
    1: "Apple",
    2: "Banana",
    3: "Cherry"
}

# Display the current dictionary
print("Current dictionary:", my_dict)

# Take input for the new key and value
key = int(input("Enter the new key: "))
value = input("Enter the value: ")

# Add the new key-value pair
my_dict[key] = value

# Display the updated dictionary
print("Updated dictionary:", my_dict)
