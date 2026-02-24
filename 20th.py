# 20. Write a function to capitalize the first letter of each word in a string. 
def capitalize_first_letter(s):
    return s.title()
# Example usage
input_string = "hello world! this is a test."
output_string = capitalize_first_letter(input_string)
print(f"Original string: {input_string}")
print(f"Capitalized string: {output_string}")