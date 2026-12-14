# compare two strings to see if the characters in the first string are in the second string;
def hidden_string(s1, s2):
    for char in s1:
        if char not in s2:
            return False
    return True
s1=input("Enter a string:")
s2=input("Enter a string:")
if hidden_string(s1, s2):
    print("All characters of the first string are present in the second string.")
else:
    print("Not all characters of the first string are present in the second string.")


