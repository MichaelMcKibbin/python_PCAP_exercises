# Get user input
text1 = input("Enter the first string: ")
text2 = input("Enter the second string: ")
# Empty string check
if text1 == "" or text2 == "":
    print("One or both strings are empty. Please enter valid strings.")
else:
    # Normalize the strings by removing spaces and converting to lowercase
    normalized_text1 = ''.join(text1.split()).lower()
    normalized_text2 = ''.join(text2.split()).lower()
    # Check if the sorted characters of both strings are equal
    if sorted(normalized_text1) == sorted(normalized_text2):
        print("The strings are anagrams.")
    else:
        print("The strings are not anagrams.")