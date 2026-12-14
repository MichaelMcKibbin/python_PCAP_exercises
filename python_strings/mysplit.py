def mysplit(strng):
    # search for spaces in the string and split the string into a list of words
    # if the string is empty or contains only spaces, return an empty list
    if strng.strip() == "":
        return []
    return strng.split()


print(mysplit("To be or not to be, that is the question"))
print(mysplit("To be or not to be,that is the question"))
print(mysplit("   "))
print(mysplit(" abc "))
print(mysplit(""))

# Other comparators
# ==
print('alpha' == 'alpha')

# !=
print('alpha' != 'Alpha')
print('beta' > 'Beta')

# >
print('beta' > 'alpha')

# >=
print('beta' >= 'alpha')

# <
print('alpha' < 'beta')
print('alpha' < 'alphabet')

# <=
print('alpha' <= 'beta')



# Demonstrating the sorted() function:
first_greek = ['omega', 'alpha', 'pi', 'gamma']
first_greek_2 = sorted(first_greek)

print(first_greek)
print(first_greek_2)

print()

# Demonstrating the sort() method:
second_greek = ['omega', 'alpha', 'pi', 'gamma']
print(second_greek)

second_greek.sort()
print(second_greek)


s1 = 'Where are the 000 snows of yesteryear?'
s2 = s1.split()
print(s2)
s3 = sorted(s2)
print(s3)
print(s3[1])