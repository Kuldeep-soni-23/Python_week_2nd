# 29. Write a function to merge two dictionaries and handle key collisions by summing values. 
def merge_dicts_sum_values(dict1, dict2):
    merged = dict1.copy()  # Start with a copy of the first dictionary
    for key, value in dict2.items():
        if key in merged:
            merged[key] += value  # Sum values if key exists
        else:
            merged[key] = value  # Add new key-value pair if key doesn't exist
    return merged

# Example usage
dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 4, 'c': 5, 'd': 6}
result = merge_dicts_sum_values(dict1, dict2)
print("Merged dictionary:", result)