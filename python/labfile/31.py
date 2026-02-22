# Program to check if a given key exists in a dictionary

# Sample dictionary
my_dict = {
    1: "Apple",
    2: "Banana",
    3: "Cherry",
    4: "Mango"
}

# Take key input from the user
key = int(input("Enter the key to check: "))

# Check if the key exists using 'in' operator
if key in my_dict:
    print(f"Yes, the key {key} exists in the dictionary.")
else:
    print(f"No, the key {key} does not exist in the dictionary.")
