# Object-Oriented Programming
# ideas: class, object, property, method, encapsulation, inheritance, grammar vs class, superclass, subclass;
# instance vs class variables: declaring, initializing;
# __dict__ property (objects vs classes)
# private components (instance vs classes), name mangling;
# methods: declaring, using; the self parameter;
# instrospection: hasattr() (objects vs classes), __name__, __module__, __bases__ properties;
# inheritance: single, multiple, isinstance(), overriding, not is and is operators;
# constructors: declaring and invoking;
# polymorphism;
# the __str__() method;
# multiple inheritance, diamonds.

# Object-Oriented Programming (OOP) is a programming paradigm (a distinct set of coding techniques) based on the concept of objects. An object is an entity which combines data and code.
#
# The data is stored in the form of fields (also known as attributes or properties), and code is represented in the form of functions (also known as methods).
#
# The bundling of data and the methods which operate on that data, or restricting direct access to the data, is called encapsulation.
# # Example
#
# class TheClass:
#     class_variable = True  # This is a class variable (property).
#
#     def __init__(self):
#         self.instance_variable = False  # This is an instance variable.
#
#     def do_this(self):  # This is a class function (method).
#         return TheClass.class_variable
#
#
# An object is an incarnation of ideas expressed in a class, while a class is a kind of recipe which can be used to create an object.
# # Example
#
# class TheClass:
#     pass
#
# the_object = TheClass()  # the_object is an object of TheClass class.
#
#
# Classes form a hierarchy in which the more specialized classes (known as subclasses) are placed below the more general or abstrac classes (known as superclasses). Note: the hierarchy grows from top to bottom, like the roots of a tree, rather than the branches.
# # Example
#
# class A:
#     class_variable = 1
#
#     def do(self):
#         self.instance_variable = 2;
#
# class B(A):
#     pass
#
#
# o = B()
# o.do()
# print(o.class_variable, o.instance_variable)
#
#
# Note: the code above outputs 1 2 to the screen.
#
#
#
# Inheritance is a mechanism of basing a class upon another class, retaining a similar implementation and a common set of traits. The process can be also defined as deriving new classes (subclasses) from existing ones (superclasses or base classes).
# # Example
#
# class TheSuperclass: # This is TheSubclass's superclass.
#     pass
#
#
# class TheSubclass(TheSuperclass): # This is TheSuperclass's subclass.
#     pass
#
#
# In the inheritance hierarchy, a class's component that is defined later (in the inheritance sense) overrides the same component that has been defined earlier.
#
# Single inheritance happens when a certain class has only one direct superclass.
#
# Multiple inheritance takes place when a class has more than one direct superclass.
#
# The diamond problem term describes issues that may derive from multiple inheritance. The problem appears when a class is a subclass of more than one superclass derived from one common super-super-class.
#
# Polymorphism is a mechanism which enables the programmer to modify the behavior of any of the object's superclasses without modifying these classes themselves.
#
# Composition is the process of composing an object using other different objects.
#
# Introspection is the ability of a program to examine the type or properties of an object at runtime.
#
# Reflection is the ability of a program to manipulate the values, properties, and/or functions of an object at runtime.

# Every existing object may be equipped with three groups of attributes:
# a name that uniquely identifies it within its home namespace;
# a set (maybe empty) of individual properties which make it original and unique;
# a set of methods to perform specific activities, able to change the object itself, or some of the other objects.
#
# The simplest Python class can be defined in the following way:
#
# class TheClass:
#     pass
#
#
# The instantiation (creation of the object which is an instance of the class) is done in the following way:
#
# the_object = TheClass()
#
#
# Any class or object component (either a method or property) must be accessed using dotted notation (i.e. the_object.component).
#
# Python objects, when created, are gifted with a small set of predefined properties and methods. One of them is a variable named __dict__ (it's a dictionary). The variable contains the names and values of all the properties (variables) the object is currently carrying.
#
# Each class (not object!) is equipped with a string variable named __name__, which contains the name of the class itself, and with a tuple named __bases__, which contains classes (not class names!) which are direct superclasses of the class.
#
# All classes and objects have a string variable named __module__, which stores the name of the module containing the definition of the class.
#
# An instance variable is a kind of property which is closely connected to the object (class instance), not to the class itself. Each of the objects (even when the objects are derived from the same class) can have a different set of instance variables. Modifying the instance variable of any object has no impact on all the remaining objects.
#
#
# A class variable is a property which exists in just one copy and is stored outside any object. Class variables aren't shown in an object's __dict__ dictionary – they can be found inside the class's __dict__ dictionary. Remember that a class variable always presents the same value in all class instances (objects).
#
# A variable (either a class or instance) becomes private (inaccessible directly from outside the class/object) if its name starts with two underscores (___). Such a variable can be unhidden by the mechanism called name mangling. For example, a property named __property defined inside an object named the_object, being an instance of the TheClass class, can be accessed directly as:
#
# the_object._TheClass__property
#
# Mangling won't work if you add an instance variable outside the class code.
#
# Referencing to a non-existent class/object component raises the AttributeError exception. To check a component's existence, the hasattr() function can be used, which expects two arguments to be passed to it:
# the class or the object being checked;
# the string with the name of the property whose existence has to be reported.
#
# The function returns either True or False.
#
# A method is a function embedded inside a class. Every Python method is obliged to have at least one parameter – a method may be invoked without an argument, but must not be declared without parameters). The first (or even only) parameter is usually named self, and the name suggests the parameter's purpose – it identifies the object for which the method is invoked.
#
# If you want the method to accept parameters other than self, you should:
# place them after self in the method's definition;
# deliver them during invocation without specifying self.
# The self parameter is used to obtain access to the object's instance and class variables, as well as to invoke other object/class methods from inside the class.

# A method called __init__() is a constructor. If a class has a constructor, it is invoked automatically and implicitly when the object of the class is instantiated.
#
# When a class has a superclass and:
# it doesn't have its own constructor, then a superclass constructor is invoked implicitly during class creation;
# has its own constructor, then a superclass constructor has to be invoked explicitly.
#
# The constructor:
# is obliged to have the self parameter (it's set automatically, as usual)
# may have more parameters than just self; if this happens, the way in which the class name is used to create the object must reflect the __init__() definition;
# can be used to set up the object, in other words, to properly initialize its internal state, create instance variables, instantiate any other objects if their existence is needed, etc.
# cannot return a value;
# cannot be invoked directly either from the object or from inside the class – you can only invoke a constructor from any of the object's superclass constructors.
#
# When Python needs any class/object to be presented as a string, it tries to invoke a method named __str__() from the object and to use the string it returns. The method can be overridden to construct adequate and useful behavior.
# # Example
#
# class A:
#     pass
#
#
# class B:
#     def __str__(self):
#         return "object!"
#
#
# a = A()
# b = B()
# print(a, b)
#
#
# The code above outputs <__main__.A object at 0x7ffa07c3adc0> object! to the screen.
#
# To define a class named SubClass as a subclass of a superclass or superclasses, the following syntax has to be used:
# # Example 1
#
# class Subclass(SuperClass):
#     pass
#
#
# or
#
# # Example 2
#
# class Subclass2(SuperClass_1, Superclass_2):
#     pass
#
#
#
#
# To check if a particular class is a subclass of any other class, a function named issubclass(ClassOne, ClassTwo) is used. The function returns True if the ClassOne class is a subclass of the ClassTwo class, and False otherwise. Note: each class is considered to be a subclass of itself.
# # Example
#
# class A:
#     pass
# class B(A):
#     pass
#
#
# print(issubclass(A, B), issubclass(B, A), issubclass(B, B))
#
#
# The code above outputs False True True to the screen.
#
# To detect if an object is an instance of a certain class, a function named isinstance(the_object, TheClass) is used. The function returns True if the_object object is an instance of the TheClasclass, or False otherwise.
# # Example
#
# class A:
#     pass
#
#
# class B:
#     pass
#
#
# o = A()
# print(isinstance(o, A), isinstance(o, B))
#
#
# The code above outputs True False to the screen.

# The is operator checks whether two variables refer to the same object. If they do, the expression evaluates to True, and to False otherwise.
#
# # Example
#
# class A:
#     pass
#
#
# o1 = A()
# o2 = o1
# o3 = A()
# print(o1 is o2, o1 is o3)
#
#
# The code above outputs True False to the screen.
#
# The super() function, when used inside any class methods, gives access to the superclass without needing to know its name. It can be said that the super() function creates a context in which you don't have to pass the self argument to the method being invoked – this is why it's possible to activate the superclass constructor using only one argument.
#
# You can use this mechanism not only to invoke the superclass constructor, but also to get access to any of the resources available inside the superclass.
#
# # Example
#
# class A:
#     def __init__(self):
#         print("A's __init__()")
#
#
# class B(A):
#     def __init__(self):
#         super().__init__()
#         A.__init__(self)
#         pass
#
# o = B()
#
#
# The code presented above outputs A's __init__() twice to the screen.
#
#
# The Method Resolution Order (MRO for short) is a strategy in which a particular programming language scans through the upper parts of a class's hierarchy in order to find the method it currently needs. Python does this in the following order:
# find it inside the object itself;
# find it in all classes involved in the object's inheritance line from bottom to top.
#
# (If there is more than one class inside a certain level of the inheritance, the classes at this level are scanned from left to right in the order in which they have been put in the inheritance declaration.)
#
# If both of the above fail, an exception (AttributeError) is raised.
#
# # Example
#
# class A:
#     def do(self):
#         print("A")
#
#
# class BL(A):
#     def do(self):
#         print("BL")
#
#
# class BR(A):
#     def do(self):
#         print("BR")
#
#
# class C(BR, BL):
#     pass
#
#
# o = C()
# o.do()
#
#
# The code above outputs BR to the screen.
#
# When the class tries to impose an order different than that described above, a TypeError is raised with a message which reads:
#
# Cannot create a consistent method resolution order (MRO) for bases xxx and yyy.
#
# Note: Due to an illegal C class inheritance declaration, the code below causes TypeError to be raised:
#
# # Example
#
# class A:
#     pass
#
# class B(A):
#     pass
#
# class C(A, B):
#     pass
#
# o = C()
#
#
# Replacing class C(A, B) with class C(B, A) removes the error.

class Package:
    spam = ""

    def __init__(self, content):
        Package.spam += content + ";"

envelope_1=Package("Caps")
envelope_2=Package("Transistors")
print(envelope_2.spam)