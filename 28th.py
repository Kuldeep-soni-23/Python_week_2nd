# 28. Write a program to remove all None values from a list. 
original_list = [1, None, 2, None, 3, None, 4, 5]
filtered_list = []
for item in original_list:
    if item is not None:
        filtered_list.append(item)
print("Original list:", original_list)
print("Filtered list:", filtered_list)