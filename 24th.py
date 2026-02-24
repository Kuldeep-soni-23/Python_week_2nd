# 24. Write a function to flatten a nested list. 
def flatten(nested_list):
    flat_list = []
    for item in nested_list:
        if isinstance(item, list):
            flat_list.extend(flatten(item))  # Recursively flatten the sublist
        else:
            flat_list.append(item)  # Add non-list items directly to the flat list
    return flat_list
# Example usage
nested_list = [1, [2, 3], [4, [5, 6]], 7]
flat_list = flatten(nested_list)
print(f"Original nested list: {nested_list}")
print(f"Flattened list: {flat_list}")