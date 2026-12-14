import os

try:
    stream = open("file.txt", "rt")
    character = stream.read(1)
    while character != "":
        print(character, end="")
        character = stream.read(1)
    stream.close()
except IOError as exception:
    print("I/O error occurred: ", os.strerror(exception.errno))

