def count_vowels(string):
    # Using sum() + map() + lambda to count vowels without control flow
    return sum(map(lambda ch: ch.lower() in "aeiou", string))

# Example usage
string = "Beautiful Python Programming"
print("Number of vowels:", count_vowels(string))
