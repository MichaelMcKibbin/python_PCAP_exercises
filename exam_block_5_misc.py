# Miscellaneous
# list comprehensions: the if operator, using list comprehensions;
# lambdas: defining and using lambdas, self-defined functions taking lambda as arguments; map(), filter()
# closures: meaning; defining, and using closures;
# I/O Operations: I/O modes, predefined streams, handles; text/binary modes;
# open(), errno and its values; close()
# .read(), .write(), .readline(), readlines(), and bytearray()

# Miscellaneous – Generators
# A Python generator is a class containing a piece of specialized code able to produce a series of values, and to control the iteration process. The generator returns a series of values, and in general, is (implicitly) invoked more than once.
#
# An iterator protocol is a way in which an object should behave in order to conform to the rules imposed by the context of the for and in statements. An object conforming to the iterator protocol is called an iterator.
#
# An iterator must provide two methods:
#
# __iter__(), which should return the object itself and which is invoked once (it's needed for Python to successfully start the iteration)
#
# __next__(), which is intended to return the next value (first, second, and so on) of the desired series – it will be invoked by the for/in statements in order to pass through the next iteration; if there are no more values to provide, the method should raise the StopIteration exception.
#
# Example: the following code implements an iterator which generates the desired number of first Fibonacci sequence elements.
#
# class Fib:
#     def __init__(self, last):
#         self.__last = last
#         self.__current = 0
#         self.__prev_1 = self.__prev_2 = 1
#
#
#     def __iter__(self):
#         return self
#
#
#     def __next__(self):
#         self.__current += 1
#         if self.__current > self.__last:
#             raise StopIteration
#         if self.__current in [1, 2]:
#             return 1
#         return_value = self.__prev_1 + self.__prev_2
#         self.__prev_1, self.__prev_2 = self.__prev_2, return_value
#         return return_value
#
#
# for i in Fib(10):
#     print(i, end=" ")
#
#
# The code produces the following output:
#
# 1 1 2 3 5 8 13 21 34 55
#
#
# Miscellaneous – the yield statement
# The main disadvantage of the iterator protocol is the need to save the state of the iteration between subsequent __iter__() invocations. This is why Python offers a much more effective, convenient, and elegant way of writing iterators. The concept is based on a mechanism provided by the yield keyword.
#
# You may think of the yield keyword as a smarter sibling of the return statement, with one essential difference – a function containing the yield statement should not be invoked explicitly as, in fact, it isn't a function anymore; it's a generator object.
#
# The invocation of such a function will return the object's identifier, not the series we expect from the generator.
#
# Values returned by subsequent generator invocations can be turned into a list using the list() function.
#
# Example: this is what a very simple generator may look like:
#
# def double_step(n):
#     for i in range(0, 2*n, 2):
#         yield i
#
# for v in double_step(5):
#     print(v, end=" ")
#
#
# The code prints the desired number of values, which start from 0 and form an arithmetic progression with a difference of 2.
#
# Example: a Fibonacci series generator which utilizes the yield concept may be implemented like this:
#
# ddef Fib(n):
#     p = pp = 1
#     for i in range(n):
#         if i in [0, 1]:
#             yield 1
#         else:
#             n = p + pp
#             pp, p = p, n
#             yield n
#
# print(list(Fib(10)))
#
#
# Its output is exactly the same as the one produced by the previous variant of the code.

# List comprehensions
# List comprehension is an element of Python syntax which allows the programmer to create a new list either using the values of an existing list or generated "on the fly" by the for clause of another generator expression.
#
# Example: the following comprehension:
#
# new_list = [10 ** ex for ex in range(3)]
#
#
# produces the following new list: [1, 10, 100], and assigns it to the new_list variable.
#
# The effects of this comprehension expression are equivalent to these produced by the code snippet shown below:
#
# new_list = []
# for element in range(3):
#     new_list.append(10 ** element)
#
#
# To control the process of comprehension, the if clause can be used.
#
# Example: the following comprehension:
#
# new_list = [10 ** ex for ex in range(3) if ex % 2 != 0]
#
#
# appends a new element to the newly created list only when x is an odd value. Its equivalent looks like this:
#
# new_list = []
# for element in range(3):
#     if element % 2 != 0:
#         new_list.append(10 ** element)
#
#
# Both variants set the new_list variable which contains only one element: [10]
#
# The if clause used outside the comprehension presents more flexible behavior, and may take the following form:
#
# expression_1 if condition else expression_2
# which is in fact an operator evaluating to expression_1 when condition is true, and expression_2 otherwise.
#
# Example:
#
# new_list = []
# for x in range(10):
#     new_list.append(1 if x % 2 == 0 else 0)
#
#
# sets the new_list variable with the following list:
#
# [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
#
# The lambda function
# In Python, a lambda function is a function without a name (an anonymous function). Its declaration takes the following form:
#
# lambda parameters : expression
#
# Such a clause returns the value of the expression when taking into account the current values of the lambda's arguments. Note that the parameters part can be empty – in this case, the lambda function takes no arguments at all.
#
# Example:
#
# just_two  = lambda : 2
# square_of = lambda x : x * x
# power_of  = lambda x, y : x ** y
# for a in range(3):
#     print(square_of(a), power_of(a, just_two()))
#
#
# The output of the snippet looks like this:
#
# 0 0
# 1 1
# 4 4
#
# A lambda function can be passed to another function as an argument, and invoked. Such a technique may simplify the code, and allows the programmer to avoid writing functions which are invoked only once.
#
# def print_x_y(arg, function):
#     print("f(" + str(arg) + ")=" + str(function(arg)))
#
#
# print_x_y(3, lambda x: 1 / x)
# print_x_y(3, lambda x: x * x)
# print_x_y(3, lambda x: x ** x)
#
#
# The above snippet produces the following output:
#
# f(3)=0.3333333333333333
# f(3)=9
# f(3)=27

# The map() function
# The map() function applies a function (e.g. a lambda) passed by its first argument to all the elements of its second argument, and returns an iterator delivering all subsequent function results. You can use the resulting iterator in a loop, or convert it into a list using the list() function.
#
# Example: The code presented below:
#
# import math
#
# list_x = [x for x in range(5)]
# list_y = list(map(lambda x: x * x, list_x))
# print(list_y)
#
# for x in map(lambda x: int(math.sqrt(x)), list_y):
#     print(x, end=' ')
# print()
#
#
# prints the following two lines to the screen:
#
# [0, 1, 4, 9, 16]
# 0 1 2 3 4
#
# The sample shows the power of lambdas – the same algorithm, encoded without lambdas, would be longer and less legible.
#
#
# The filter() function
# The filter() function, as the name suggests, filters its second argument (e.g. a list) while being guided by directions flowing from the function (e.g. a lambda) specified as the first argument (the function is invoked for each list element, just like in map()). The list's elements for which the function returns True pass the filter, and the other elements are rejected.
#
# The filter() function returns an iterator – just like the map() function.
#
# Example:
#
# list_in = [x for x in range(-5, 6, 2)]
# list_out = list(filter(lambda x: x > 0, list_in))
# print(list_out)
#
#
# The above snippet's output looks like this:
#
# [1, 3, 5]
#
# The filter() function accepts only those elements whose values are greater than 0, and the other elements are rejected.

# Closures
# Closure is a technique which allows the storing of values in spite of the fact that the context in which they have been created does not exist anymore.
#
# Example:
#
# def outer(parameter):
#     local_var = parameter
#
#     def inner():
#         return local_var
#
#     return inner
#
#
# function = outer(1)
# print(function())
#
#
# Explanation:
#
# the inner() function returns the value of the local_var variable, accessible inside its scope, as inner() can use any of the entities at the disposal of the outer() function;
#
# the outer() function returns a copy of the inner() function that has been frozen at the moment of outer()'s invocation; the frozen function includes its full environment, along with the states of all local variables, which also means that the value of the local_var variable is successfully retained, even though the outer() function has already ceased to exist;
#
# in effect, the code is fully valid, and outputs 1 to the screen;
#
# the function returned during the outer() invocation is a closure.
#
#
# Example: the following code presents a closure designed to embed its string argument within a pair of <tag> and </tag> tags (the name of the tag is passed to the closure during initialization).
#
# def define_mark(mark):
#     opening_mark = mark
#     closing_mark = mark.replace("<", "</")
#
#     def embed(text):
#         return opening_mark + text + closing_mark
#
#     return embed
#
#
# bold = define_mark("<b>")
# italic = define_mark("<i>")
#
# print(bold(italic("The Heading")))
#
#
# The code outputs <b><i>The Heading</i></b> to the screen.

# File streams
# A file stream is a communication channel interconnected between a program and its environment (e.g. a disk file or a terminal).
#
# A standard stream is a file stream set up when the program begins execution. There are three standard streams, accessible via the sys module:
#
# sys.stdin (standard input) connected to a terminal input device (e.g. a keyboard) by default (this is the channel where the input() function reads its data from)
# sys.stdout (standard output) connected to a terminal output device (e.g. a display) by default (this is the channel where the print() function writes its data to)
# sys.stderr (standard error output) connected to a terminal output device by default (this is the channel where Python sends its error messages to)
#
# There are two basic operations performed on the stream:
#
# read from the stream: the portions of the data are retrieved from the file and placed in a memory area managed by the program (e.g. a variable)
# write to the stream: the portions of the data from the memory (e.g. a variable) are transferred to the file.
#
# There are three basic modes used to open the stream:
#
# read mode: a stream opened in this mode allows read operations only; trying to write to the stream will cause an exception (the exception is named UnsupportedOperation, which inherits OSError and ValueError, and comes from the io module)
# write mode: a stream opened in this mode allows write operations only; attempting to read the stream will cause the exception mentioned above;
# append mode: a stream opened in this mode allows writes at the end of the file.
#
#
#
# A file handle is an object which encapsulates all the stream's details and provides a unified interface to all necessary stream operations and attributes. The handle object may be derived from one of the following classes:
#
# RawIOBase
# BufferedIOBase
# TextIOBase
#
# All these classes are derived from the IOBase superclass.
#
# The only way to obtain a functional object of the above classes is to invoke a function named open(). The object is discarded and the stream is closed when the .close() method is invoked.
#
# Due to the type of the stream's contents, all the streams are divided into text and binary streams.
#
# The text streams are structured in lines and contain typographical characters (letters, digits, punctuation, etc.)
# The binary streams don't contain text, but rather a sequence of bytes of any value.
#
# When the stream is open and it's told that the data in the associated file will be processed as text (or there is no such advisory at all), it switches to text mode.
#
# When the stream is open and it's told to do so, it switches to binary mode, in other words, its contents are taken as-is, without any conversions.

# File streams – cont.
# The opening of the stream is performed in the following way:
#
# stream = open(file, mode = 'r', encoding = None)
#
# the open() function returns a stream object; otherwise, an exception is raised (e.g. FileNotFoundError if the file you're going to read doesn't exist)
# the file parameter specifies the name of the file to be associated with the stream;
# the mode parameter specifies the open mode used for the stream; it's a string filled with a sequence of characters, and each of them has its own special meaning;
# the encoding parameter specifies the encoding type (e.g. UTF-8 when working with text files)
# the opening must be the very first operation performed on the stream.
#
# Possible open modes and their codes passed as the second open() function argument are:
#
# read (coded as 'r')
#
# the stream will be opened in read mode;
# the file associated with the stream must exist and has to be readable.
# write (coded as 'w')
#
# the stream will be opened in write mode;
# the file associated with the stream doesn't need to exist; if it doesn't exist it will be created; if it exists, it will be truncated to the length of zero (erased).
# append (coded as 'a')
#
# the stream will be opened in append mode;
# the file associated with the stream doesn't need to exist; if it doesn't exist, it will be created; if it exists, the virtual recording head will be set at the end of the file (the previous contents of the file remain untouched).
# read and update (coded as 'r+')
#
# the stream will be opened in read and update mode;
# the file associated with the stream must exist and has to be writeable.
# write and update (coded as 'w+')
#
# the stream will be opened in write and update mode;
# the file associated with the stream doesn't need to exist; if it doesn't exist, it will be created; if it exists the virtual recording head will be set at the end of the file (the previous content of the file remains untouched).
#
#
# Selecting text and binary modes is done in the following way:
#
# if there is a letter b at the end of the mode string, it means that the stream is to be opened in binary mode;
# if the mode string ends with a letter t, the stream is opened in text mode;
# text mode is the default behaviour assumed when no binary/text mode specifier is used.
# Closing is the operation performed on a stream and is done by an argumentless method named .close().
#
# Each IOError object is equipped with a property named errno (the name comes from the phrase error number) which contains an integer value representing a code of the last occurrence of the error. Some of the useful errno values come from the errno module. These are:
#
# errno.EBADF → Bad file number.
# errno.EEXIST → File exists.
# errno.EFBIG → File too large.
# errno.EISDIR → Is a directory.
# errno.EMFILE → Too many open files.
# errno.ENOENT → No such file or directory.
# errno.ENOSPC → No space left on device.
# A complete list of errno codes is available here.
#
# An error code contained in errno can be translated into text form by the os.strerror(error_code) function.
#
# Example: the snippet below is a simple example of how stream errors can be handled:
#
# import os
#
# try:
#     stream = open("c:/users/user/Desktop/file.txt", "rt")
#     # Actual processing goes here.
#     stream.close()
# except IOError as exception:
#     print("The file could not be opened:", os.strerror(exception.errno))

# File streams – cont.
# Reading from a text stream can be done character by character using the .read(chunk_size) method with an argument set to 1; the method returns a string with a length of one if the invocation is successful, or a zero-length string when there is no data to read.
#
# Example: the following snippet shows a way in which a text file can be copied to the screen.
#
# import os
#
# try:
#     stream = open("textfile.txt", "rt")
#     character = stream.read(1)
#     while character != "":
#         print(character, end="")
#         character = s.read(1)
#     stream.close()
# except IOError as exception:
#     print("I/O error occurred: ", os.strerror(exception.errno))
#
#
# Note: end-line characters are read in the same way as all other characters from the file – this is why we use the end="" clause.
#
# The same task can be done line by line using the .readline() method, which returns a string with a complete line read from the file, or an empty string when there are no more lines to read in the file.
#
# Example: the following snippet does the same job as the previous one.
#
# import os
#
# try:
#     stream = open("textfile.txt", "rt")
#     line = stream.readline()
#     while line != "":
#         print(line, end="")
#         line = stream.readline()
#     stream.close()
# except IOError as exception:
#     print("I/O error occurred:", os.strerror(exception.errno))
#
#
#
#
# Another option is to read the file as a whole using the .readlines() method, which returns a list of strings containing all the lines read from the file.
#
# Example:
#
# import os
#
# try:
#     stream = open("test.py", "rt")
#     lines = stream.readlines()
#     for line in lines:
#         print(line, end="")
#     stream.close()
# except IOError as exception:
#     print("I/O error occurred:", strerror(exception.errno))
#
#
# It is also possible to treat the open() function result as an iterator, which automatically generates a sequence of lines (strings) read from the file. You can expect that the .close() method is implicitly invoked when any of the file reads reaches the end of the file.
#
# Example:
#
# import os
#
# try:
#     for line in open("textfile.txt", "rt"):
#         print(line, end="")
# except IOError as exception:
#     print("I/O error occurred: ", os.strerror(exception.errno))
#
#
# Writing to the text stream is performed with the help of the .write(string) method, which sends its string argument to the associated file. No end-line character is implicitly added.
#
# Example: the snippet below creates a text file named "newfile.txt" from scratch and fills it with 100 lines filled with 10 asterisks each.
#
# import os
#
# try:
#     stream = open("newfile.txt", "wt")
#     for i in range(100):
#         stream.write("*" * 10 + "\n")
#     stream.close()
# except IOError as exception:
#     print("I/O error occurred: ", os.strerror(exception.errno))
#
#
# Note: removing the + "\n" from the function's argument causes the output file to contain only one line.

# File streams – cont.
# In order to operate with raw bytes Python has a dedicated sequence class named bytearray. Objects of the class can be used to store portions of data read in or written to a binary stream. To obtain an object of the bytearray class, one of the class constructors should be invoked, e.g.:
#
# data = bytearray(10)
#
#
# Such an invocation creates a bytearray object named data, able to store ten bytes, and fills the array with zeros. You can treat any of the bytearray elements as integer values, and index the array in a routine way.
#
# To write a bytearray's contents to a binary stream, the .write(array) method can be used. The whole of the array's contents is sent to the stream.
#
# To read a bytearray's contents from a binary stream, the .readto(array) method can be used. The method returns the number of successfully read bytes and tries to fill the whole space available inside its argument. If there are more data in the file than space in the argument, the read operation will stop before the end of the file. Otherwise, the method's result may indicate that the byte array has only been filled fragmentarily.
#
# Example: the following code creates a file named 'file.bin', fills it with 95 bytes of values from 32 to 127, closes the stream, and reopens it in read mode in order to read its contents into a separate bytearray.
#
# import os
#
# byte = bytearray(1)
# bytes_95 = bytearray(95)
# try:
#     out_stream = open("file.bin", "wb")
#     for i in range(32,127):
#         byte[0] = i;
#         out_stream.write(byte)
#     out_stream.close();
#     in_stream = open("file.bin", "rb")
#     read_in = in_stream.readinto(bytes_95)
#     in_stream.close()
#     print(read_in,"byte(s) read in")
#     for i in range(95):
#         print(chr(bytes_95[i]), end='')
# except IOError as exception:
#     print("I/O error occurred:", os.strerror(exception.errno))
#
#
#
#
# An alternative way of reading the contents of a binary file is offered by the method named read(). The method, invoked without arguments, tries to read all the contents of the file into the memory, making them a part of a newly created object of the bytes class.
#
# This class has some similarities to bytearray, with one significant difference – it's immutable, and can be easily converted into a bytearray object.
#
# Note: this technique should not be used if you're not sure that the file's contents will fit the available memory. If the read()codel> method is invoked with an argument, it specifies the maximum number of bytes to be read.
#
# Example: the following code does the same job as the previous one.
#
# import os
#
# byte = bytearray(1)
# try:
#     out_stream = open("file.bin", "wb")
#     for i in range(32,127):
#         byte[0] = i;
#         out_stream.write(byte)
#     out_stream.close();
#     in_stream = open("file.bin", "rb")
#     bytes_95 = bytearray(in_stream.read())
#     in_stream.close()
#     for i in range(95):
#         print(chr(bytes_95[i]), end='')
# except IOError as exception:
#     print("I/O error occurred:", os.strerror(exception.errno))
#
#
#
# Prev Next

foo=[x for x in range(4)]
spam=[x for x in foo[1:-1]]
print(spam[1])