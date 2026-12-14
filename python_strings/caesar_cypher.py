# # Caesar cipher - encrypting a message.
# text = input("Enter your message: ")
# cipher = ''
# for char in text:
#     if not char.isalpha():
#         continue
#     char = char.upper()
#     code = ord(char) + 1
#     if code > ord('Z'):
#         code = ord('A')
#     cipher += chr(code)
#
# print(cipher)
#
# # Caesar cipher - decrypting a message.
# cipher = input('Enter your cryptogram: ')
# text = ''
# for char in cipher:
#     if not char.isalpha():
#         continue
#     char = char.upper()
#     code = ord(char) - 1
#     if code < ord('A'):
#         code = ord('Z')
#     text += chr(code)
#
# print(text)


# Custom Caesar cipher - encrypting a message with chosen shift.
text = input("Enter your message: ")
shift = int(input("Enter the shift value: "))

# validate shift value
# if input is invalid, ask user to try input again
while shift < 1 or shift > 25:
    print("Invalid shift value. Please enter a value between 1 and 25.")
    shift = int(input("Enter the shift value: "))

cipher = ''
for char in text:
    # preserve non-alphanumeric characters
    if not char.isalnum():
        cipher += char
        continue
    # leave digits unchanged
    if char.isdigit():
        cipher += char
        continue
    # preserve case of letters
    if char.isupper():
        code = ord(char) + shift
        if code > ord('Z'):
            code -= 26
    else:
        code = ord(char) + shift
        if code > ord('z'):
            code -= 26
    cipher += chr(code)


print(cipher)
