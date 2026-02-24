# 16. Create a function that checks whether a string is a palindrome. 

def is_palindrom(s):
    s = s.replace(" ","").lower()
    return s == s[::-1]
string = "A man a plan a canal Panama"
if is_palindrom(string):
    print(f'"{string}" is a palindrome ')
