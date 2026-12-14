#!/usr/bin/env python3
import platform

if __name__ == "__main__":
    print("Run as a program")
else:
    print("Imported as a module")


print(platform.platform(aliased = False, terse = False))
print(platform.platform(aliased = True, terse = True))
print(platform.machine())
print(platform.processor())
print(platform.system())
print(platform.version())
print(platform.python_implementation())
print(platform.python_version_tuple())