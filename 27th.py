# 27. Write a function to find the missing number from a list of 1 to N. 
def find_missing_number(lst,n):
    expected_sum = n * (n + 1) // 2  # Sum of first N natural numbers
    actual_sum = sum(lst)  # Sum of numbers in the list
    missing_number = expected_sum - actual_sum  # The missing number is the difference
    return missing_number
# Example usage
numbers = [1, 2, 4, 5]  # Missing number is 3
n = 5  # Total numbers from 1 to N
missing = find_missing_number(numbers, n)
print(f"The missing number is: {missing}")