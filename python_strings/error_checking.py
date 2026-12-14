# None of the code below is meant to be run in production environments. It is for educational purposes only.
#
# try:
#     raise TypeError
# except TypeError as te:
#     print("TypeError exception occurred:", te)
# x=input("Enter a number: ")

# temp='21.2 C'
# print(temp.isalnum())




# try:
#     print(1/0)
# except ArithmeticError:
#     print("An error occurred while trying to divide by zero.")
# except ZeroDivisionError:
#     print("You can't divide by zero!")
# x=input("Enter a number: ")
#

try:
    raise ArithmeticError("An arithmetic error occurred.")
    raise ZeroDivisionError("Division by zero!")
except (ArithmeticError, ZeroDivisionError) as err:
    print(err.args)
x=input("Enter a number: ")



num1=1
num2='2'
# num3=num1+num2 # This will raise a TypeError exception because you cannot add an integer and a string.
print(num1==num2)
print("num1 is an integer and num2 is a string, so they are not equal.")
# print(num3)


whole_pizza="This is an 8 slice pizza!"
num_of_slices=whole_pizza[12:13]
portion=whole_pizza[13:18]
print(f"This is an {num_of_slices} {portion} pizza!")





# Nonetype example
# This code will raise a TypeError exception.
import traceback

def foo(x):
    assert x
    return 1/x

try:
    print(foo(0))
except ZeroDivisionError:
    print("zero")
except:
    print("some")
    # output error type to console
traceback.print_exc()


# # AssertionError example
from math import tan, radians
angle = int(input('Enter integral angle in degrees: '))

# We must be sure that angle != 90 + k * 180
assert angle % 180 != 90
print(tan(radians(angle)))



# Index error example
# The code shows an extravagant way
# of leaving the loop.

the_list = [1, 2, 3, 4, 5]
ix = 0
do_it = True

while do_it:
    try:
        print(the_list[ix])
        ix += 1
    except IndexError: # handle the case when ix is out of range
        do_it = False

print('Done')


# KeyboardInterrupt example
# This code cannot be terminated
# by pressing Ctrl-C.

from time import sleep
seconds = 0

while True:
    try:
        print(seconds)
        seconds += 1
        sleep(1)
    except KeyboardInterrupt:
        print("Don't do that!")
        break # Add 'break' here to allow exiting the loop when Ctrl-C is pressed.



# MemoryError example
# This code will eventually run out of memory.
# This code causes the MemoryError exception.
# Warning: executing this code may affect your OS.
# Don't run it in production environments

string = 'x'
try:
    while True:
        string = string + string
        print(len(string))
except MemoryError:
    print('This is not funny!')



# OverflowError example
# This code will eventually cause an OverflowError.
# Warning: executing this code may affect your OS.
# Don't run it in production environments!

# The code prints subsequent
# values of exp(k), k = 1, 2, 4, 8, 16, ...

from math import exp

ex = 1

try:
    while True:
        print(exp(ex))
        ex *= 2
except OverflowError:
    print('The number is too big.')


# ImportError example
# One of these imports will fail - which one?

try:
    import math
    import time
    import abracadabra

except:
    print('One of your imports has failed.')



#KeyError example
# How to abuse the dictionary
# and how to deal with it?

dictionary = { 'a': 'b', 'b': 'c', 'c': 'd' }
ch = 'a'

try:
    while True:
        ch = dictionary[ch]
        print(ch)
except KeyError:
    print('No such key:', ch)

