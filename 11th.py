# 11. Write a program to sort a list in ascending order. 
numbers = [1,3,4,2,5,6,3]
for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if numbers[j] < numbers[i]:
            numbers[i] = numbers[j]
            numbers[j] = numbers[i]
        
print("Sorted list in ascending order:", numbers)