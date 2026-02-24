# 9. Write a function to count the frequency of elements in a list. 

def count_fre(value):
    frequency = {}
    for i in value:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1
    return frequency
my_list = [1,2,2,3,4,4,5,5,5,6]
freq_count = count_fre(my_list)
print("Frequency count:", freq_count)