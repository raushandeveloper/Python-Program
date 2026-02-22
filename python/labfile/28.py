def common_letters(str1, str2):
    # Convert both strings to sets to get unique letters
    set1 = set(str1.lower())
    set2 = set(str2.lower())
    
    # Find common letters using set intersection
    common = set1 & set2
    
    # Filter only alphabets and return as sorted list
    return sorted([ch for ch in common if ch.isalpha()])

# Example usage
str1 = "Programming"
str2 = "Algorithms"
print("Letters present in both strings:", common_letters(str1, str2))
