# Modules and Packages
# import variants; advanced qualifiying for nested modules
# dir(); the sys.path variable
# math: ceil(), floor(), trunc(), factorial(), hypot(), sqrt(); random: random(), seed(), choice(), sample()
# platform: platform(), machine(), processor(), system(), version(), python_implementation(), python_version_tuple()
# rationale (why do we need modules?), __pycache__, __name__, public variables, __init__.py
# searching for/through modules/packages; nested packages vs. directory tree

# The essentials of modules and packages
# A namespace is a space (understood in a non-physical context) in which some names exist and the names don't conflict with each other (i.e., there are no two objects with the same name).
#
# A module is a file containing Python definitions and statements which can be imported and used by another Python code.
#
# A package is a way of structuring a module's namespace by using dotted module names. It can be said that the module is a hierarchical collection of modules.
#
# To import a module and to make its content available, the import directive is used. Let's assume that there is a module named mod which contains a function named fun(). The following import forms can be used:
# import mod
# the clause contains the import keyword followed by the name of the imported module (or a comma-separated list of names)
# when any of the imported module's entities (variables, functions, classes, etc.) should be used, its name must be encoded in the dotted (qualified) form, e.g. mod.fun().
# from mod import fun
# the clause starts with the phrase from module_name followed by the name (or a comma-separated list of names) of the imported module's entity/entities;
# when any of the imported names is used inside the code, its name must be used as is, without any dots or qualification, e.g. fun();
# Note: unless you know all the names provided by the module, you may not be able to avoid name conflicts inside your current namespace.
# from mod import *
# the clause is similar to the previously presented variant, but uses an asterisk (*) instead of any explicit name/names. The asterisk works as a wild card and implicitly imports all the module's entities;
# the names of any of the imported entities must be used as is – no qualification is allowed.
# A built-in function named dir() can be used to obtain an alphabetically sorted list which contains all entity names available in the module passed to the function as an argument, e.g. print(dir(math)) will print a list of the math module's contents.
#
#
# The math module
# The math module comes with the standard Python release, and contains some useful constants and functions for carrying out mathematical operations. Note: all trigonometrical functions take their arguments expressed in radians.
# math.pi → π constant value.
# math.e → Euler's number value.
# math.sqrt(x) → the square root of x.
# math.sin(x) → the sine of x.
# math.cos(x) → the cosine of x.
# math.tan(x) → the tangent of x.
# math.asin(x) → the arcsine of x.
# math.acos(x) → the arccosine of x.
# math.atan(x) → the arctangent of x.
# math.radians(x) → a function that converts x from degrees to radians.
# math.degrees(x) → acting in the other direction (from radians to degrees).
# math.sinh(x) → the hyperbolic sine.
# math.cosh(x) → the hyperbolic cosine.
# math.tanh(x) → the hyperbolic tangent.
# math.asinh(x) → the hyperbolic arcsine.
# math.acosh(x) → the hyperbolic arccosine.
# math.atanh(x) → the hyperbolic arctangent.
# math.exp(x) → finds the value of ex.
# math.log(x) → the natural logarithm of x.
# math.log(x, b) → the logarithm of x to base b.
# math.log10(x) → the decimal logarithm of x (more precise than math.log(x, 10)).
# log2(x) → the binary logarithm of x (more precise than math.log(x, 2)).
# math.ceil(x) → the ceiling of x (the smallest integer greater than or equal to x).
# math.floor(x) → the floor of x (the largest integer less than or equal to x).
# math.trunc(x) → the value of x truncated to an integer (be careful – it's not an equivalent of either ceil or floor).
# math.factorial(x) → returns x! (x has to be an integral and not a negative).
# math.hypot(x, y) → returns the length of the hypotenuse of a right-angle triangle with the leg lengths equal to x and y (the same as math.sqrt(pow(x, 2) + pow(y, 2)) but more precise).

# The random module
# The random module delivers some mechanisms allowing you to operate with pseudorandom numbers.
#
# A random number generator takes a value called a seed, treats it as an input value, calculates a "random" number based on it (the method depends on the chosen algorithm) and produces a new seed value. The length of a cycle in which all seed values are unique may be very long, but it is finite – sooner or later the seed values will start repeating, and the generating values will repeat, too. The initial seed value, set during the start of the program, determines the order in which the generated values will appear.
#
# The seed() function directly sets the generator's seed. Possible variants of its invocation are:
# seed() – sets the seed with the current time which makes the seed a bit unpredictable;
# seed(int_value) – sets the seed with the integer value int_value.
# The random module's pseudorandom generator is available through the following functions:
# random() → produces a float number x, which falls within the range 0.0 ≤ x < 1.0.
#
# Example:
#
# import random
#
# random.seed(0)
# print(random.random())
#
#
# The code will always print the same value, regardless of the number of launches.
#
# random.randrange(start, stop ,step) → produces an integer number x, which is taken from the range start ≤ x < stop with step step. Note: the start argument defaults to 0 and the step argument defaults to 1
#
# Example: all of the invocations below are equivalent:
#
# import random
#
# print(random.randrange(100))
# print(random.randrange(0,100))
# print(random.randrange(0,100,1))
#
#
# random.randint(start, stop) → equivalent of random.randrange(start, stop+1);
#
# choice(sequence) → chooses a "random" element from the input sequence (e.g. a list or tuple) and returns it;
#
# sample(sequence, elements_to_choose=1) → returns a list (a sample) consisting of the elements_to_choose elements (which defaults to 1) "drawn" from the input sequence.
#
# The platform module
# The platform module lets you access the underlying platform's data, that is, the hardware, the operating system, and the interpreter version information. Some of the module's functions are:
# platform.platform(aliased = False, terse = False) → returns a string describing the underlying hardware architecture and OS.
# platform.aliased → when set to True (or any non-zero value) it may cause the function to present the alternative underlying layer names instead of the common ones.
# terse → when set to True (or any non-zero value) it may convince the function to present a briefer form of the result (if possible).
#
# platform.machine() → returns a string with the generic name of the host processor.
#
# platform.processor() → returns a string with the real name of the host processor.
#
# platform.system() → returns a string with the generic name of the host OS.
#
# platform.version() → returns a string with the version of the host OS.
#
# platform.python_implementation() → returns a string denoting the Python implementation (expect CPython here, unless you decide to use any non-canonical Python branch).
#
# platform.python_version_tuple() → returns a three-element tuple filled with:
# the major part of Python's version;
# the minor part;
# the patch level number.
# The complete list of currently available, community-led Python modules can be found here.

# How Python deals with modules
# When a certain module is imported for the first time, Python converts its contents into a semi-compiled code which can be used to execute module functions faster.
#
# The semi-compiled files are placed in the directory named __pycache__, located in the same directory in which the source module exists.
#
# If the source file of a module is named mod.py, its semi-compiled counterpart will be named mod.cpython-xy.pyc where x and y are numbers derived from your Python's version number.
#
# There is a special built-in variable named __name__ whose value:
# is set to "__main__" when the module is run as a standalone code;
# is set to the source file's name (excluding .py) when the file is imported as a module.
#
# Example: the snippet below can be used to determine the context in which the source file is used.
#
# if __name__ == "__main__":
#     print("Run as a program")
# else:
#     print("Imported as a module")
#
#
# If the name of any module entities starts with _ or __, the entity should be treated as private and not used outside the module.
#
# The very first line of a Python source file can start with #!, in which case it's called the shabang, shebang, hashbang, poundbang, or even the hashpling line. From Python's point of view, it's just a comment. For Unix and Unix-like OSs (including MacOS) such a line instructs the OS on how to execute the contents of the file (in other words, what program needs to be launched to interpret the text). This is what it may look like in some environments:
#
# #!/usr/bin/env python3
#
# The module of the name given in the import directive is searched inside directories whose names are listed in the sys.path variable (it's a list of strings). The first element of the list is the directory in which the code that performs the import resides. The user is allowed to modify the sys.path contents in order to limit or extend the range of directories being searched through.
#
# Packages
# A group of Python source files deployed in a certain subtree of the file system may form a package. Let's assume that the following set of files and directories exists:
#
#
# [any directory]
#         │
#         └── package             ← directory
#             │
#             ├── gearbox.py      ← file: contains turn_on() function
#             │
#             ├── __init__.py     ← empty file
#             │
#             └── subpackage      ← directory
#                 │
#                 └── engine.py   ← file: contains start() function
#
#
# A source file named __init__.py located in a certain place of the directory structure defines the root of the package, in other words, it determines the location and name of the package. If the file is not empty, its contents will be executed when any of the package's modules is imported, so it may be used to initialize the package's state.
#
# Importing a module from within a package requires more detailed import specifications. If we assume that the package directory is listed in the sys.path variable, it's guaranteed that it will be searched through when Python is looking for modules.
# If you want to invoke the turn_on() function provided by the gearbox.py module located inside the package package, this is the way you can do it:
#
# import package.gearbox
#
# package.gearbox.turn_on()
#
#
# An alternative way of achieving almost the same effect is the following:
#
# from package.gearbox import turn_on
#
# turn_on()
#
#
# Note the difference in the invocation syntax.
#
# This form of import will work, too:
#
# from package.gearbox import *
#
# start()
#
#
# Invoking the start() function delivered by the engine.py module provided by the subpackage subpackage existing in the package package can be gained in the following three ways:
#
# # Example 1
# import package.subpackage.engine
#
# package.subpackage.engine.start()
#
#
# # Example 2
# from package.subpackage.engine import start
#
# start()
#
#
# # Example 3
# from package.subpackage.engine import *
#
# start()
#
# Executing the imports above (Examples 1-3) will provoke Python to create two __pycache__ directories located under the package and subpackage directories, and will fill them with .pyc files, which contain semi-compiled code of the modules imported. In effect, the subtree contents structure will look like this:
#
# [any directory]
#         └── package
#                │
#                ├── gearbox.py
#                ├── __init__.py
#                ├── __pycache__
#                │   ├── gearbox.cpython-39.pyc
#                │   └── __init__.cpython-39.pyc
#                └── subpackage
#                    ├── engine.py
#                    └── __pycache__
#                        ├── engine.cpython-39.pyc
#                        └── __init__.cpython-39.pyc

#