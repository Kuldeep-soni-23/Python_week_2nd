# 1. Write a function to check if a number is even. 

def  even_odd(num):
    if num%2==0:
        print("even number")
    else:
        print("odd number")

num = int(input("Enter the number : "))
even_odd(num)