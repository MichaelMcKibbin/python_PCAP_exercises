# IBAN Validator.

iban = input("Enter IBAN, please: ")
iban = iban.replace(' ','') # Remove spaces from the IBAN

if not iban.isalnum():
    print("You have entered invalid characters.")
elif len(iban) < 15:
    print("IBAN entered is too short.")
elif len(iban) > 31:
    print("IBAN entered is too long.")
else:
    iban = (iban[4:] + iban[0:4]).upper() # Rearranging the IBAN. Moving the first four characters to the end and converting to uppercase.
    iban2 = ''
    for ch in iban:
        if ch.isdigit():
            iban2 += ch
        else:
            iban2 += str(10 + ord(ch) - ord('A')) # Converting letters to numbers (A=10, B=11, ..., Z=35)
    iban = int(iban2)
    if iban % 97 == 1: # Checking if the IBAN is valid using the modulo 97 operation.
        print("IBAN entered is valid.")
    else:
        print("IBAN entered is invalid.")
