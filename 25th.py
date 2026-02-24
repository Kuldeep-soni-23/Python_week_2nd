# 25. Write a program to find the second highest number in a list. 
numbers = [10,23,23,43,2,23,45,65,23,43,23,45,65,23,43,23,45,650,23,43,23,45,65]
unique_numbers = list(set(numbers)) # Remove duplicates
print(unique_numbers)
unique_numbers.sort() # Sort the unique numbers
print(unique_numbers)
if len(unique_numbers) < 2:
    print("There is no second highest number.")
else:
    second_highest = unique_numbers[-2] # Get the second last element
    print(f"The second highest number is: {second_highest}")