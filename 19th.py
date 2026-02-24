# 19. Write a function to remove all punctuation from a string. 
def remove_punctuation(s):
    punctuation = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
    for char in s:
        if char in punctuation:
            s = s.replace(char, "")
    return s
# Example usage
input_string = "Hello, World! This is a test."
output_string = remove_punctuation(input_string)
print(f"Original string: {input_string}")
print(f"String without punctuation: {output_string}")