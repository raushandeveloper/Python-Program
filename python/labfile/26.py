from collections import Counter

def top_n_frequent_chars(string, n):
    # Count frequency of each character
    freq_counter = Counter(string)
    
    # Get the top 'n' most common characters
    top_n = freq_counter.most_common(n)
    
    # Print the result in the desired format
    result = [(char, count) for char, count in top_n]
    return result

# Example usage
string = "aaaaabbbbcccc"
n = 2
print(f"Top {n} most frequent characters:", top_n_frequent_chars(string, n))
