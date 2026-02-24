# 4. Create a program that removes duplicates from a list. 
or_list = [1,2,2,3,4,4,5,6,7,7,8,9]
new_list = []
for i in or_list:
    if i not in new_list:
        new_list.append(i)
print("The list after removing duplicates is:", new_list)