# 3. Write a program to find the maximum and minimum in a list. 
num = [1,2,3,4,5,6,7,8,9]
for i in range(len(num)):
    max_num = max(num)
    min_num = min(num) 
print("The maximum number in the list is:", max_num)
print("The minimum number in the list is:", min_num)