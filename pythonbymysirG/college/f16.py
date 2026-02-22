char = input("Enter a single alphabet:")
if len(char) == 1 and char.isalpha():
  if char.lower() in ['a','e','i','o','u']:
    print(f"{char} is a vowel")
  else:
    print(f"{char} is a consonant")
else:
  print("Invalid input! please enter a single alphabet")


