def count_vowels(s):
    # Count vowels in a string using sum() and lambda
    return sum(map(lambda ch: ch.lower() in "aeiou", s))

def sort_by_vowel_count(strings):
    # Sort the list based on vowel counts using sorted() and key parameter
    return sorted(strings, key=count_vowels)

# Example usage
words = ["apple", "banana", "grapes", "orange", "kiwi", "mango"]
sorted_words = sort_by_vowel_count(words)

print("Original list:", words)
print("Sorted list by vowel counts:", sorted_words)
