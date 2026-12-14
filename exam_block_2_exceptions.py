# Exceptions
# except, finally, except:-except; except:-else:, except (e1, e2)
# the hierarchy of exceptions;
# raise, raise ex, assert
# event classes, except E as e, the arg property;
# self-defined exceptions; defining and using user-created exceptions.

# Exceptions
# In Python, exceptions are events which break the normal course of code execution.
#
# Exceptions can be handled using the try-except clause, or left alone, which causes abnormal program termination.
#
# To ensure that an exception is handled in a controlled way, the following syntax has to be used (the parts of the code highlighted are optional):
#
# try:
#     # The part of the code which can raise an exception.
# except:
#     # The part of the code designed to handle a possible exception.
# else:
#     # The part of the code executed when no exception is raised.
# finally:
#     # The part of the code that is *always* executed.
#
#
# The else: and finally: branches are not obligatory and can be omitted.
#
# Code example:
#
# x, y = 1, 0
# try:
#     result = x / y
# except:
#     print("ZeroDivisionError")
# else:
#     print("Success")
# finally:
#     print("Completed")
#
#
# The sample code prints ZeroDivisionError when thr y variable is zero, and Success otherwise. The text Completed is always printed, no matter whether the exception has been raised or not.
# The text Success is presented when the y variable is non-zero.
# Note that the finally: branch, if it exists, is executed even when any of the other branches causes an error and raises an exception.
#
# All Python exceptions are objects of dedicated classes and the classes form a hierarchy.
#
# The top-most class is named BaseException, and some of its direct subclasses are:
# Exception, which gathers events caused by program execution failures;
# KeyboardInterrupt, which is raised when the user triggers an OS action designed to interrupt a running program (e.g. presses the Ctrl-C key combination)
# SystemExit, which is raised implicitly when a Python program executes the exit() function.
# Some of the most useful Exception class subclasses are:
#
# ArithmeticError, which may appear during mathematical evaluations – its subclasses describe more specific failures like:
# ZeroDivisionError, which should be self-explanatory;
# OverflowError, which is raised when the result of any operation is too large to be stored in the computer memory (e.g. 2. ** 100000).
# LookupError, which is connected to problems caused by improper use of data aggregates. It includes:
# IndexError, which is raised when the code tries to access a non-existent sequence element, for example, if lst is an empty list, the expression lst[0] will raise IndexError;
# KeyError, which is when the situation applies to non-sequential collections like dictionaries, for example, if dir is an empty directory, the expression dir["key"] will raise KeyError.
# TypeError, which is triggered by operations which misuse argument types (e.g. "1" > 1)
#
# ImportError, which is caused by invalid import directives (e.g. import nonexistentmodule)
#
# AssertionError, which is raised when the assert instruction fails (e.g. assert True == False)
#
# AttributeError, which appears when the program performs an invalid attribute reference (e.g. object.nonexistent_attribute = 0)
#
# FileNotFoundError, which is raised when you try to open a non-existent file using "r" mode.

# Exceptions – cont.
# When more than one exception may be raised inside one try: block, and each of the exceptions requires a different treatment, another variant of try-except is used (the parts of the code highlighted are optional):
#
# try:
#     # The part of the code which can raise more than one exception.
# except Exception_1:
#     # The part of the code designed to handle Exception_1 exceptions.
# except Exception_n
#     # The part of the code designed to handle Exception_n exceptions.
# except:
#     # The default part of the code designed to handle other (unhandled) exceptions.
# else:
#     # The part of the code executed when no exception is raised.
# finally:
#     # The part of the code that is *always* executed.
#
#
# When an exception goes to one of the enlisted except branches, no other branch will be executed.
#
# When there is no except Exception_n branch which matches the raised exception, and there is no default except: branch, the exception remains unhandled and triggers the default Python behavior, unless it is handled in a further part of the code.
#
# Code example:
#
# x, y = 1, 0
# try:
#     value = int(input("Enter value: "))
#     print("Reciprocal of the value is", 1 / value)
# except ValueError:
#     print("ValueError")
# except ZeroDivisionError:
#     print("ZeroDivisionError")
# except:
#     print("An unidentified exception")
# else:
#     print("Success")
# finally:
#     print("Completed")
#
#
# The sample code prints ValueError when the user inputs a string which cannot be converted into an integer value.
#
# If the user enters 0, the code prints ZeroDivisionError.
#
# If any other exception is raised (e.g. the user presses Ctrl-C instead of entering a value) and the default except: branch is present, the text An unidentified exception is printed. The message that reads Completed is printed unconditionally.
#
# When the user inputs a reasonable integer value and the reciprocal is successfully calculated, the result is outputted to the screen, and if the else: branch exists, the text Success followed by Completed appears on the screen.
#
# The else: branch (if it exists) must be specified after all the except branches.
#
# The default except: branch must be specified after all the except Exception_n: branches.
#
# The finally: branch (if it exists) must be specified as the last of all branches.

# Exceptions – cont.
# As Python analyzes exception branches in the same order in which they appear in the source code, it means than more general except Exception_n branches should follow the most specialized ones, in other words, knowing that ZeroDivisionError is a subclass of ArithmeticError, it is recommended to put the latter branch before the former one, like this:
#
# try:
#     pass
# except ZeroDivisionError:
#     pass
# except ArithmeticError:
#     pass
#
#
# Swapping the branches will make the second branch unreachable, like here:
#
# try:
#     pass
# except ArithmeticError:
#     pass
# except ZeroDivisionError:
#     pass
#
#
# Note that in this case, ZeroDivisionError will go to the ArithmeticError branch, as Python chooses the first matching branch and does not search for any (possibly) better match.
#
# If you want to handle more than one exception in the same except branch, you can use the following syntax:
#
# try:
#     # Some code.
# except (Exception_1, Exception_2):
#     # Handling two different exceptions occurs here.
#
#
# Exceptions are collected together in a way which resembles a tuple.
#
#
#
# Code example:
#
# try:
#     value = float(input("Enter value: "))
#     print(2. / value)
#     print(2. ** value)
# except ZeroDivisionError:
#     print("more specialized")
# except ArithmeticError:
#     print("more general")
# except:
#     print("other")
# else:
#     print("success")
#
#
# The sample code prints more specialized when the user inputs 0.
#
# The text more general is outputted when the user enters values large enough to evoke the OverflowError exception during a power calculation. As the exception is a subclass of the ArithmeticError class, it will go to the second exception branch.
#
# Placing ArithmeticError in the first branch will not allow the code to enter the ZeroDivisionError branch anymore.
#
# The text other will be printed when the exception raised does not match any of the previous branches.
#
# The text success appears when the calculation is successful and no exception has been raised.

# Exceptions – cont.
# The assert instruction is used to check conditions which are crucial for further program execution. It is used to protect selected parts of the code from data which can lead to erroneous code behavior. The instruction's syntax is:
#
# assert condition
#
#
# If the condition evaluates to a value which is neither zero, nor None, nor an empty string, the program continues its execution.
#
# If the condition is anything else, the execution is suspended and the AssertionError exception is raised. The exception can be handled in a routine way, just like any other one.
#
# # Example
# try:
#     value = float(input("Enter value: "))
#     assert value != 0  # can be shortened to assert value
#     print("Reciprocal of the value is", 1 / value)
# except AssertionError:
#     print("Invalid value")
#
#
# The sample code prints Invalid value when the user inputs 0, and prints the reciprocal calculation result otherwise.
#
# Any of the built-in or user-defined exceptions can be raised manually on demand using the raise instruction. The instruction's syntax is:
#
# raise exception
#
#
# The instruction can be used in any context, including except: branches.
#
# # Example
# try:
#     value = float(input("Enter value: "))
#     if value == 0:
#         raise ZeroDivisionError
#     print("Reciprocal of the value is", 1 / value)
# except ZeroDivisionError:
#     print("Invalid input")
#
#
# The sample code prints Invalid input when the user inputs 0. Note that the exception has been raised manually, before the division has taken place.

# Exceptions – cont.
# The specialized, argumentless variant of the raise instruction can be used only during ongoing exception handling. In other words, it is illegal to execute it outside except branches. The instruction is designed to re-raise the same exception which is currently being handled. It allows the programmer to partially handle the exception and explicitly delegate further handling to other parts of the code.
#
# As exceptions are able to propagate through function boundaries, any exception may be handled outside the function in which it was raised.
#
# Note: try-except blocks can be nested, which means that certain block can be placed in any part of other blocks.
#
#
# Code example:
# def top():
#     try:
#         raise ZeroDivisionError
#     except:
#         print("at the top")
#         raise
#
#
# def middle():
#     top()
#
#
# try:
#     top()
# except:
#     print("on the bottom")
#
#
# The sample code prints the following lines:
#
# at the top
# on the bottom
#
# The first output line is printed inside the top() function, during the handling of the manually raised ZeroDivisionError exception.
#
# The second output line is produced by the main part of the ode as the re-raised exception leaves the top() function, oversteps the middle() function body, and is finally handled by the except branch at the lowest level of code execution.

# Exceptions – cont.
# In general, exceptions are objects of built-in class hierarchy which form a tree with the BaseException class as the top-most class (root class). A part of the tree which presents some of the most common exceptions is shown below:
#
# The hierarchy of exceptions.
#
# An extended except: syntax exists which is dedicated not only to handling an exception, but also to catching the exception's object, which carries additional information allowing you to explore its details. It looks like this:
# try:
#     # The part of the code which can raise an exception.
# except ExceptionClass as exception_object:
#     # The part of the code designed to handle the possibly raised exception.
#
#
# The exception_object variable is an instance of the ExceptionClass class, with all the consequences of this fact.
#
# The __str__() of the exception classes is defined in a way which lets you explore the informative message associated with a particular certain exception.
#
# Code example:
# s = "test string"
# try:
#     s = s[100]
# except Exception as exc:
#     print(exc)
#
#
# The sample code will print: string index out of range.
#
#
# Some usable exception class properties are:
# the __name__ variable, which corresponds to the exception's name;
# the __subclasses__() function, which returns a list of objects representing all the exception's subclasses;
# moreover, instances of exception classes contain the args variable, which is a tuple that gathers all arguments passed to the exception class constructor (self is not counted here, so if the constructor receives no arguments, the tuple is empty).
# Code example:
# print(ArithmeticError)
# print(ArithmeticError.__subclasses__())
#
# try:
#     raise ZeroDivisionError
# except Exception as exc:
#     print(exc.args)
# try:
#     raise ZeroDivisionError(2, "nd exception")
# except Exception as exc:
#     print(exc.args)
#
#
# The code produces the following output:
#
# <class 'ArithmeticError'>
# [<class 'FloatingPointError'>, <class 'OverflowError'>, <class 'ZeroDivisionError'>]
# ()
# (2, 'nd exception')
#
# The output contains:
#
# a reference to the ArithmeticError class;
# a list of references to the ArithmeticError sub-classes;
# an empty args tuple from the object created by default with an argumentless constructor invocation;
# a two-element args tuple from the object created with a two-argument constructor invocation.

# Exceptions – cont.
# Users are allowed to extend the existing exception hierarchy in order to cover their specific needs. Any of the existing exception classes can be used as a base for the new (sub)tree, although it makes sense to choose only these exceptions which are related to the problem domain being programmed (e.g. it's rather a bad idea to use ZeroDivisionError as a base for exceptions connected to network communication).
#
# If the new hierarchy should not be closely connected to Python's exception tree, it is reasonable to derive it from any of the top-level classes, like Exception.
#
# The newly created class exceptions follow the routine rules governing the classification of exceptions.
#
# Code example:
# class RangeError(IndexError):
#     pass
#
#
# class Collection:
#     def get(self, index):
#         if not (1 <= index <= 10):
#             raise RangeError
#         return 42
#
#
# stuff = Collection()
# try:
#     print(stuff.get(1))
#     print(stuff.get(0))
# except IndexError as error:
#     print("failure")
#
#
# The code produces the following output:
#
# 42
# failure
#
# The output contains:
#
# a value returned by the normal .get() invocation;
# a message produced by the IndexError exception handler (note that the exception handled is actually an IndexError subclass).
#
# It is also possible to equip the newly defined exception with a richer set of attributes than the original when required by the problem domain.
#
# Code example:
# class RangeError(IndexError):
#
#     __errors = 0
#
#     def __init__(self, the_index):
#         IndexError.__init__(self, "erroneous index: " + str(the_index))
#         RangeError.__errors += 1
#
#     def get_error_counter(self):
#         return RangeError.__errors
#
#
# class Collection:
#     def get(self, index):
#         if not (1 <= index <= 10):
#             raise RangeError(index)
#         return 42
#
#
# stuff = Collection()
# try:
#     print(stuff.get(1))
#     print(stuff.get(0))
# except RangeError as error:
#     print("failure")
#     print(error)
#     print(error.get_error_counter())
#
#
# The code produces the following output:
#
# 42
# failure
# erroneous index: 0
# 1
#
# The output contains:
#
# a value returned by the normal .get() invocation;
# a message produced by the RangeError exception handler;
# a string representation of the exception object produced by the superclass's __str__() function invocation;
# a value returned by the .get_error_counter() function.

