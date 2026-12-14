import sys
from sys import path

#papipth.append('..\\modules')
path.append('E:\\REPOS_LOCAL\\PythonLearning\\PythonEssentials2\\my_python_modules')
path.append('E:\\REPOS_LOCAL\\PythonLearning\\PythonEssentials2\\my_python_packages')
path.append('E:\\REPOS_LOCAL\\PythonLearning\\PythonEssentials2\\my_python_packages\\extrapack.zip')


for p in sys.path:
    print(p)

from my_python_modules.module import suml, prodl
from my_python_modules import module
import extra.iota
import extra.good.best.sigma
from extra.good.best.tau import funT

zeroes = [0 for i in range(5)]
ones = [1 for i in range(5)]
print(suml(zeroes))
print(prodl(ones))

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
    print("counter= ", module.__counter)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
#    sys.exit() # can be used here to prevent users running the code as a script.

print(extra.iota.funI())

print(extra.good.best.sigma.funS())
print(funT())

# using aliasing

import extra.good.best.sigma as sig
import extra.good.alpha as alp

print(sig.funS())
print(alp.funA())

# importing from a zip file
import extra.good.best.sigma as sig
import extra.good.alpha as alp
from extra.iota import funI
from extra.good.beta import funB

print(sig.funS())
print(alp.funA())
print(funI())
print(funB())

from random import randint

for i in range(2):
    print(randint(1, 2))  # print a random integer between 1 and 2 (both included)):

import math
result=math.e != math.pow(2,4)
print(int(result))
