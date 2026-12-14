# ask user for input
text = input("Enter a string: ")
# check if reverse of string equals string discounting spaces and treating upper and lower case as the same
normalized_text = ''.join(text.split()).lower()
if normalized_text == normalized_text[::-1]: # check if the normalized string is equal to its reverse
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")