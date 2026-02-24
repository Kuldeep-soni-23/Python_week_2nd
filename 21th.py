# 21. Create a list comprehension to get squares of all even numbers in a range. 
numbers = range(1, 21)  # Example range from 1 to 20
for num in numbers:
    if num % 2 == 0:
        print(num ** 2)