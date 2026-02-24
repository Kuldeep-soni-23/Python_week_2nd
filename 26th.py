# 26. Create a function to rotate a list left by k positions. 
def rotate_left(lst, k):
    # Handle cases where k is larger than list length
    k = k % len(lst)
    
    # Rotate list using slicing
    return lst[k:] + lst[:k]

# Example
numbers = [1, 2, 3, 4, 5]
result = rotate_left(numbers, 4)
print(result)

