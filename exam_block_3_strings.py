# Objectives covered by the block:
#
# Strings
# ASCII, UNICODE, UTF-8, codepoints, and escape sequences;
# ord(), chr(), literals;
# indexing, slicing, and immutability;
# iterating through;
# concatenating, multiplying, comparing (against strings and numbers)
# in, not in;
# .isxxx(), .join(), .split()
# .sort(), sorted(), .index(), .find(), .rfind()

# Strings
# Characters (alphabetical signs, digits, punctuation marks, emojis, etc.) are stored in the computer memory as numbers. The way in which certain numbers are assigned to corresponding characters is called an encoding standard. A number assigned to a certain character according to a given encoding standard is a code point.
#
# In the distant past, it was a common thing for hardware manufacturers to use their different proprietary encoding standards. For example, IBM developed a standard named Extended Binary-Coded Decimal Interchange Code (EBCDIC) which is still in use today on IBM mainframes and their clones.
#
# A commonly adopted and globally used encoding standard is American Standard Code for Information Interchange (ASCII) whose modern version uses eight bits for its code points and is able to define 256 different characters. A complete list of ASCII code points can be found here: https://en.wikipedia.org/wiki/ASCII.
#
# There are some interesting facts about ASCII which are worth mentioning:
# decimal digit code points occupy values from 48 (0x30) ("0") to 57 (0x39) ("9")
# the space code point is 32 (0x20)
# upper-case Latin letters occupy the code points from the range 65 (0x41) ("A") to 90 (0x5A) ("Z").
# lower-case Latin letters use values from 97 (0x61) ("a") to 122 (0x7A) ("z").
# note that any lower-case letter code point is greater by 32 (a space code point) than its upper-case counterpart.
# As ASCII is not able to cover the majority of symbols which are in use in languages other than English (especially those which use alphabets different than Latin) a new, more general encoding standard has been established – its name is Unicode. ASCII is a Unicode subset. Any ASCII code point has the same meaning in Unicode, but not vice versa. Unicode covers more than 143,000 characters and is accepted by nearly all currently used hardware and software products.
#
# A physical representation of Unicode characters is defined outside Unicode itself and is subject to additional standards knows as Unicode Transformation Standards (UTF). Depending on the number of bits used to carry code points, a few transformations have been defined, such as UTF-32, UTF-16, and UTF-8 (note that the latter is the dominant encoding on the WWW).
#
# Python 3 accepts UTF-8 encoded source files. All named Python entities like variables, functions, classes etc. can contain letters derived from non-Latin alphabets, although it has to be mentioned that such practice may break PEP-8 rules.
#
# Python string literals can be:
# single-line when the literal fits entirely inside one line of the source code;
# multi-line when the literal may span over more than one line of the source code.
#
# Single-line literals are delimited either by a pair of apostrophes ('string') or by a pair of quotes ("string"). Note that PEP-8 makes no special recommendation about the preferred way of quoting strings – pick a rule yourself and stick to it!
#
# Multi-line literals are delimited either by a pair of triple apostrophes ('''string''') or by a pair of triple quotes ("""string""").
#
# Apostrophe-delimited strings can contain quotes, and vice versa.
#
# An empty string is a string which contains no characters. All the strings below are empty:
#
# ''
# ""
# ''''''
# """"""
#
# If an apostrophe has to be embedded inside an apostrophe-delimited string, the inner apostrophe must be preceded (escaped) by a backslash ('King\'s College'). The same rule applies to quotes located inside quote-delimited strings.
#
# The backslash is also used to embed control characters (characters whose ASCII code points are less than 32) inside strings. Some of the characters are:
# "\n" (new line – NL) – produces a line break on terminals and inside text files;
# "\r" (carriage return – CR) – moves the cursor back to the beginning of the line;
# "\t" (horizontal tabulation – HT) – moves the cursor to the next tab stop;
# "\f" (form feed – FF) – loads a new page of papers on printers;
# "\a" (bell – BEL) – makes a beep on terminals.
# To be properly interpreted, the backslash itself has to be doubled when put inside a string ("\\").
#
# If a multi-line string spans more than one source code line, it contains an adequate number of new line characters ("\n").
#
# A couple of functions are used to transform code points into characters and vice versa:
# ord(c) which returns a character's code point as an integer value;
# chr(i) which returns a single character string obtained from a given code point.
# There are two equalities that are always true:
# ord(chr(i)) == i
# chr(ord(c)) == c

print("Hello, World!\n")  # a single-line string literal

# A multi-line string literal
print("""This is a multi-line string literal.
It can span over more than one line of the source code.
It contains a couple of new line characters.""")

# ord() and chr() functions
print(ord("A"))  # 65
print(chr(65))  # A

print(ord(chr(65))==65)
print(chr(ord("A"))=="A")


# Strings – cont.
# The length of a string is determined by the len() function:
# len("") evaluates to 0;
# len("string") evaluates to 5.
# Python strings are sequences – this means that they can be subject to:
# indexing;
# slicing;
# iterating through.
# Any of the characters contained in the string can be extracted by string indexing:
# "string"[1] evaluates to "t";
# "string"[-2] evaluates to "n".
# Using the wrong index (an index which goes beyond string boundaries) causes an IndexError exception.
# Any string can be sliced. The slicing produces a new string, leaving the original string untouched.
# "string"[2:4] evaluates to "ri";
# "string"[::2] evaluates to "srn";
# "string"[::-1] evaluates to "gnirts".
# Note: the slice which breaks string boundaries does not raise an exception – the non-existent characters are replaced by empty strings instead:
# "string"[2:100] evaluates to "ring";
# "string"[-100:-200] evaluates to an empty string.
# The for loop can be used to traverse (iterate) the string.
#
# # Example
# sample = "string"
# for char in sample:
#     print(char, end="_")
#
#
# The above code prints: s_t_r_i_n_g_.
#
# Python strings are immutable. This means that all of the following snippets will raise an exception:
#
# sample = "string"
# sample[0] = "S" # TypeError
#
#
# sample = "string"
# del sample[0] # TypeError
#
#
# sample = "string"
# sample.append("s") # AttributeError
#
#
# Data other than a string can be converted into strings or their string representation can be obtained using the str() function:
#
# # Example
# import math
#
# print(len(str(math.pi)))
#
#
# This code prints 17 on the screen.
# The in and not in operators can be applied to strings – the left operand is a string (substring) which is searched for, and the right is a string which is searched through.
#
# # Example 1
# "s" in "string"        # True
# "S" not in "string"    # True
# "ring" not in "string" # False
#
#
# # Example 2
# multi_line = """
# """
# print("\n" in multi_line)
#
#
# The above code (Example 2) prints True to the screen.


import math

print(len(str(math.pi)))
print((str(math.pi)))
print(math.pi)

# in and not in operators
print("s" in "string")        # True
print("S" not in "string")    # True
print("ring" not in "string") # False

# multiline string
multi_line = """
"""
print("\n" in multi_line) # True


# It can be said that an empty string is contained inside every string, even an empty one. Note that the expression below is always true, even if the right operand is an empty string:
#
# "" in string
#
#
# Note that c not in s is not the equivalent of not c in s – be aware of this!
#
# There are two string operators in Python:
#
# +, which performs string concatenation:
#
# string + string → string
#
#
# *, which performs string multiplication:
#
# int * string → string
#
# string * int → string
# Code example:
#
# string_1 = "string"
# string_2 = "STRING"
#
# print(string_2 + string_1)
# print(2 * string_1)
# print(string_2 * 2)
# print(2 * string_1 + 0 * string_2)
#
#
# The sample code produces the following output:
#
# STRINGstring
# stringstring
# STRINGSTRING
# stringstring
#
#
# String operators can be used in shortcut form: += and *=
#
#
# # Example 1
# my_string = "I♡U"
# my_string += "2"
# print(my_string)  # Outputs: I♡U2
#
#
# # Example 2
# my_string = "I♡U"
# my_string *= 2
# print(my_string)  # Outputs: I♡UI♡U
#
#
# Some of the functions which can be applied to strings are:
# min(str) – finds the minimal character (in a code points value sense) of the string (the string cannot be empty!)
# min('012ABCxyz') evaluates to '0';
# max(str) – behaves like min() but finds the maximal character of the argument;
# max('012ABCxyz') evaluates to 'z';
# list(str) – creates a list, and each element of the list contains one character of the argument string;
# list('abc') evaluates to ['a', 'b', 'c'].

# concatenation and multiplication
string_1 = "string"
string_2 = "STRING"
print(string_2 + string_1)  # STRINGstring
print(2 * string_1)         # stringstring
print(string_2 * 2)         # STRINGSTRING
print(2 * string_1 + 0 * string_2)  # stringstring

# String methods
# Some of the methods which can be invoked from within strings are:
#
# string.index(str) returns the index of the first occurrence of the str argument inside the string object, or raises a ValueError exception if the argument cannot be found;
# Example: "012ABCxyz".index("AB") evaluates to 3.
#
# string.count(str) counts all occurrences of the strargument inside the string object;
# Example: "alpha beta gamma".count("a") evaluates to 5.
#
# string.capitalize() returns a copy of the string object with its first character capitalized and the rest lower-case;
# Example: "tHe".capitalize() evaluates to "The".
#
# string.center(size) returns a copy of the string object centered inside a field of size width; Example: "Heading".center(15) evaluates to "    Heading    ".
#
# string.center(size, char) performs the same task as the previous variant, but fills the empty space with char instead of space;
# Example: "Heading".center(15,"-") evaluates to "----Heading----".
#
# string.endswith(str) checks if a given string object ends with the specified str substring, and returns True or False, depending on the check result;
# Example: "the end of the world".endswith("collapse") evaluates to False.
#
# string.startswith(str) checks if a given string starts with the specified str substring;
# Example: "the end of the world".startswith("the") evaluates to True.
#
#
# The result of string.find(str) is the same as that returned from the .index() method, but evaluates to -1 when the substring is not found instead of raising a ValueError exception;
# Example: "Where are the snows of yesteryear?".find("ar") evaluates to 6.
#
# string.rfind(str) does the same search as .find(), but starts its activity from the end of the string;
# Example: "Where are the snows of yesteryear?".rfind("ar") evaluates to 32.
#
# The string methods that begin with is
# Methods whose names start with is are designed to check if a string meets certain characteristics, and return True or False depending on the check result:
#
# string.isalnum() checks if a string contains only digits or alphabetical characters (letters);
# Example: "R2D2".isalnum() evaluates to True.
#
# string.isalpha() works like .isalnum(), but is interested in letters only;
# Example: "R2D2".isalpha() evaluates to False.
#
# string.isdigit() looks for decimal digits only;
# Example: "42".isdigit() evaluates to True.
#
# string.islower() is like .isalpha(), but accepts lower-case letters only;
# Example: "islower".islower() evaluates to True.
#
# string.isupper() is like .islower(), but its objects of interests are upper-case letters;
# Example: "Upper?".isupper() evaluates to False.
#
# string.isspace() identifies whitespaces only;
# Example: " \t\n\r".isspace() evaluates to True.
#
#
# A group of string methods creates a new string object using the original string contents as a base for different transformations:
#
# string.lower() returns a copy of the string with all the upper-case characters converted to lower-case;
# Example: "The End".lower() evaluates to "the end".
#
# string.upper() returns a copy of the string with all the lower-case characters converted to upper-case;
# Example: "The End".upper() evaluates to "THE END".
#
# string.swapcase() makes a new string by swapping the case of all letters within the source string;
# Example: "tHE eND".swapcase() evaluates to "The End".
#
# string.title() returns a title-cased version of the string;
# Example: "the end".title() evaluates to "The End".
#
# string.lstrip() returns a copy of the string with leading spaces removed;
# Example: "  The End  ".lstrip() evaluates to "The End  ".
#
# string.rstrip() returns a copy of the string with trailing spaces removed;
# Example: "  The End  ".rstrip() evaluates to "  The End".
#
#
#
# string.strip() combines the effects of both .rstrip() and .lstrip();
# Example: "  The End  ".strip() evaluates to "The End".
#
# string.replace(str1, str2) returns a copy of the original string in which all occurrences of the str1 argument have been replaced by the str2 argument;
# Example: "Big Bang".replace("B", "D") evaluates to "Dig Dang".
#
# Two string methods require special attention:
#
# string.join(list) returns a string which is the concatenation of the strings contained in the list. If there are no strings in the list, a TypeError exception is raised. The separator between the joined elements of the result is the string itself.
# Example: ",".join(["Little", "John"]) evaluates to "Little,John"
#
# string.split(sep) returns a list of the words found in the string, using sep as the delimiter string; if the sep argument is ommitted, a space is used as the default delimiter;
# Example: "Little,John".split(",") evaluates to ["Little", "John"].
# Example: "Little,John".split() evaluates to ["Little,John"].


s ='rhyme'
# s[0]=s[1] # TypeError: 'str' object does not support item assignment
# s=s[9] # IndexError: string index out of range
s=s[::2] # 'rhe'
s=s[-2] # 'm'

plane = "Cessna"
counter=0
for c in plane * 2:
    if c in ["1", "2"]:
        counter+=1
print(counter)

not 'a' in 'abc' # False
not ('a' not in 'abc') # True
'123' in '1-2-3' # False

foo = 'Mary had 21 little sheep'
print(foo.split()[2].isdigit()) # True
print(foo.split()[2]) # 21
print(foo.split()[1]) # had

letters = 'zyx'

new_string = sorted(letters) # ['x', 'y', 'z']

# tmp = letters.sort() # AttributeError: 'str' object has no attribute 'sort'

tmp = list(letters)
tmp.sort() # ['x', 'y', 'z']
new_string2 = ''.join(tmp) # 'xyz'

new_string3=''.join(sorted(letters)) # 'xyz'
