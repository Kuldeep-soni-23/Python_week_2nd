# 30. Create a function to find unique elements present in only one of two lists. 
def unique_elements_only(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    # Find elements in only one of the sets
    unique_elements = (set1 - set2) | (set2 - set1)
    return list(unique_elements)

# Example usage
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
result = unique_elements_only(list1, list2)
print("Unique elements:", result)