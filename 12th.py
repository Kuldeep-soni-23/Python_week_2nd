# 12. Create a program to check if a key exists in a dictionary. 
sample_dis = {'a':'asc', 'b':'bcd', 'c':'cde'}
search_dis = 'c'
if search_dis in sample_dis:
    print(f"Key '{search_dis}' is available in the dictionary.")
else:
    print(f"Key '{search_dis}' is not available in the dictionary.")