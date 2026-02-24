# 5. Write a function to reverse a list. 

def rev_list(List):
    return List[::-1]
List = [1,2,3,4,5,6,7,8,9]
reversed_list = rev_list(List)
print("The reversed list is:", reversed_list)