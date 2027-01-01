# ============================================================
# PYTHON DATA TYPES
# Complete Study Notes and Practical Examples
# ============================================================
#
# Topics:
# 1. Integer and Floating-Point Numbers (int & float)
# 2. Complex Numbers (complex)
# 3. Strings (str)
# 4. String Functions, Operators and Methods
# 5. Lists (list)
# 6. List Operations, Methods and Built-in Functions
# 7. List Indexing, Slicing and Iteration
# 8. Nested Lists and List Comprehension
# 9. Tuples (tuple)
# 10. Tuple Packing, Unpacking and Operations
# 11. Sets (set)
# 12. Set Methods, Operators and Built-in Functions
# 13. Hashing and Hash Collisions
# 14. Frozen Sets (frozenset)
# 15. Dictionaries (dict)
# 16. Dictionary Methods, Operators and Traversal
# 17. Practical Dictionary Programs
# 18. Boolean (bool)
# 19. Truth Value Testing and Boolean Operators
#
# ============================================================

# ---------------------------
# Introduction to Data Types
# ---------------------------

# Data types define the kind of value represented by an object
# and determine the operations that can be performed on it.
#
# Python treats all values as objects, and every object has
# an associated type.
#
# Important distinction:
#
# In this example:
#
# x = 10
#
# int  -> A class representing the integer data type.
# 10   -> An integer object (instance of the int class).
# x    -> A variable name referring to that object.
#
# We can check the type using type().


x = 10

print(type(x))

# Output:
# <class 'int'>


# ---------------------------
# Python Numeric Data Types
# ---------------------------

# Python provides three main built-in numeric types:
#
# 1. Integer (int)
# 2. Floating-Point (float)
# 3. Complex (complex)


# ============================================================
# 1. INTEGER (int)
# ============================================================

# An integer is a numeric data type used to represent
# whole numbers without a decimal or fractional part.
#
# Integers can be:
#
# Positive: 10, 25, 100
# Negative: -5, -20, -100
# Zero:      0
#
# Integers belong to the int class.


# ---------------------------
# Examples of Integers
# ---------------------------

age = 25
temperature = -10
students = 50
balance = 0

print(age)
# Output:
# 25

print(type(age))
# Output:
# <class 'int'>


# Other examples:

print(type(temperature))
# Output:
# <class 'int'>

print(type(students))
# Output:
# <class 'int'>

print(type(balance))
# Output:
# <class 'int'>


# ---------------------------
# Python Integers Have No Fixed Size
# ---------------------------

# Unlike fixed-width integer types commonly found in
# other programming languages, Python integers can grow
# to represent very large values.
#
# Their practical limit is mainly determined by
# the available memory.


x = 999999999999999999999999999999999999

print(x)

# Output:
# 999999999999999999999999999999999999

print(type(x))

# Output:
# <class 'int'>


# ============================================================
# INTEGER LITERALS AND NUMBER SYSTEM PREFIXES
# ============================================================

# Python supports different number systems for integer literals.
#
# The prefixes tell Python how to interpret a number.
#
# 1. Decimal      -> No special prefix
# 2. Binary       -> 0b or 0B
# 3. Octal        -> 0o or 0O
# 4. Hexadecimal  -> 0x or 0X


# ---------------------------
# Decimal (Base 10)
# ---------------------------

# Decimal is the default number system in Python.

decimal_number = 25

print(decimal_number)
# Output:
# 25


# ---------------------------
# Binary (Base 2)
# ---------------------------

# Binary literals use the prefix 0b or 0B.

binary_number = 0b11001

print(binary_number)
# Output:
# 25


# ---------------------------
# Octal (Base 8)
# ---------------------------

# Octal literals use the prefix 0o or 0O.

octal_number = 0o31

print(octal_number)
# Output:
# 25


# ---------------------------
# Hexadecimal (Base 16)
# ---------------------------

# Hexadecimal literals use the prefix 0x or 0X.

hex_number = 0x19

print(hex_number)
# Output:
# 25


# ---------------------------
# Checking Their Types
# ---------------------------

print(type(decimal_number))
# Output:
# <class 'int'>

print(type(binary_number))
# Output:
# <class 'int'>

print(type(octal_number))
# Output:
# <class 'int'>

print(type(hex_number))
# Output:
# <class 'int'>


# Important:
# Although these numbers are written using different
# number systems, Python interprets all of them as int objects.
#
# Decimal:      25
# Binary:       0b11001
# Octal:        0o31
# Hexadecimal:  0x19
#
# All represent the same integer value: 25.


# ============================================================
# UNDERSCORES IN INTEGER LITERALS
# ============================================================

# Python allows underscores inside numeric literals
# to improve readability, especially for large numbers.
#
# Underscores do not change the actual numeric value.


population = 1_000_000

print(population)
# Output:
# 1000000


# This is equivalent to:

population = 1000000

print(population)
# Output:
# 1000000


# Underscores are only for readability.
# They are not part of the actual numeric value.



# ============================================================
# 1. FLOATING-POINT NUMBERS (float)
# ============================================================

# A floating-point number is a numeric value that can contain
# a fractional or decimal part.
#
# Floating-point numbers are represented by the float class.
#
# Examples:
# 10.5
# -3.14
# 0.75
# 0.0


# ---------------------------
# Creating a float
# ---------------------------

x = 10.5

print(x)
# Output:
# 10.5

print(type(x))
# Output:
# <class 'float'>


# ---------------------------
# Scientific Notation
# ---------------------------

# Python allows very large or very small floating-point
# numbers to be represented using scientific notation.
#
# The letter 'e' means:
# "Multiply by 10 raised to the power of."


# Example 1:
x = 1.5e3

print(x)
# Output:
# 1500.0
#
# 1.5e3 = 1.5 x 10^3 = 1500.0


# Example 2:
x = 2.5e-3

print(x)
# Output:
# 0.0025
#
# 2.5e-3 = 2.5 x 10^-3 = 0.0025


# More examples:

print(1e3)       # 1000.0
print(5e2)       # 500.0
print(2.5e2)     # 250.0
print(3e-2)      # 0.03

# Note:
# Numbers written using scientific notation are still floats.



# ============================================================
# 3. COMPLEX NUMBERS (complex)
# ============================================================

# A complex number contains two parts:
#
# 1. Real part
# 2. Imaginary part
#
# Mathematical representation:
#
# a + bj
#
# a = Real part
# b = Imaginary part
# j = Imaginary unit
#
# Note:
# Mathematics commonly uses 'i' for the imaginary unit.
# Python uses 'j'.


# ---------------------------
# Creating Complex Numbers
# ---------------------------

x = 3 + 2j

print(x)
# Output:
# (3+2j)

print(type(x))
# Output:
# <class 'complex'>


# More examples:

print(5 + 3j)
print(-2 + 4j)
print(7 - 2j)
print(3j)
print(-5j)

# These are all complex numbers.


# ---------------------------
# Real Part and Imaginary Part
# ---------------------------

z = 3 + 2j

print(z.real)
# Output:
# 3.0

print(z.imag)
# Output:
# 2.0

# Important:
# Python returns both real and imaginary parts as floats.


# Negative imaginary part:

z = 5 - 3j

print(z.real)
# Output:
# 5.0

print(z.imag)
# Output:
# -3.0


# ---------------------------
# Absolute Value / Magnitude
# ---------------------------

# The abs() function returns the magnitude of a complex number.
#
# Magnitude is the distance between the origin (0, 0) and
# the point representing the complex number on the complex plane.
#
# Formula:
#
# |a + bj| = sqrt(a^2 + b^2)


z = 3 + 4j

print(abs(z))
# Output:
# 5.0


# ---------------------------
# Addition of Complex Numbers
# ---------------------------

# Real parts are added together.
# Imaginary parts are added together.

z1 = 3 + 2j
z2 = 4 + 5j

print(z1 + z2)
# Output:
# (7+7j)

# Rule:
# (a + bj) + (c + dj) = (a+c) + (b+d)j


# ---------------------------
# Subtraction of Complex Numbers
# ---------------------------

z1 = 5 + 4j
z2 = 2 + 3j

print(z1 - z2)
# Output:
# (3+1j)

# Rule:
# (a + bj) - (c + dj) = (a-c) + (b-d)j


# ---------------------------
# Multiplication of Complex Numbers
# ---------------------------

# Multiplication uses the distributive property.
#
# Important mathematical rule:
#
# j * j = -1

z1 = 2 + 3j
z2 = 4 + 5j

print(z1 * z2)
# Output:
# (-7+22j)

# Calculation:
#
# (2 + 3j)(4 + 5j)
# = 8 + 10j + 12j + 15j^2
# = 8 + 22j - 15
# = -7 + 22j


# ---------------------------
# Division of Complex Numbers
# ---------------------------

z1 = 6 + 4j
z2 = 2 + 2j

print(z1 / z2)
# Output:
# (2.5-0.5j)

# Note:
# Python performs complex-number division automatically.
#
# The result is:
# 2.5 - 0.5j


# ---------------------------
# Complex Conjugate
# ---------------------------

# The conjugate changes the sign of the imaginary part.
#
# 3 + 2j  ->  3 - 2j
# 3 - 2j  ->  3 + 2j
#
# Python provides the conjugate() method.

z = 3 + 2j

print(z.conjugate())
# Output:
# (3-2j)


# ---------------------------
# Comparison of Complex Numbers
# ---------------------------

# Complex numbers support equality and inequality comparisons.

z1 = 3 + 2j
z2 = 3 + 2j

print(z1 == z2)
# Output:
# True

print(z1 != z2)
# Output:
# False

# Important:
# Python does not support ordinary ordering comparisons
# between complex numbers, such as:
#
# z1 > z2
# z1 < z2
#
# This is because complex numbers do not have a natural
# ordering like integers and floats.




# ============================================================
# 3. STRINGS (str)
# ============================================================

# A string is a sequence of characters used to represent
# text data in Python.
#
# Strings are represented by the str class.
#
# A string can be enclosed in:
#
# 1. Single quotes:  ' '
# 2. Double quotes:  " "
# 3. Triple single quotes:  ''' '''
# 4. Triple double quotes:  """ """
#
# Python treats everything inside the quotation marks as text.


# ---------------------------
# Examples of Strings
# ---------------------------

name = "John"
number = "1234"
text = 'Python Programming'
message = "Hello World!"
emoji = "Python 😊"

print(name)
print(number)
print(text)
print(message)
print(emoji)


# ---------------------------
# Characters and Strings
# ---------------------------

# A character is a single symbol.
#
# Examples:
# A, a, 1, @, ❤️, ب, 你
#
# A string is a sequence of one or more characters.
#
# Examples:
#
# "A"        -> String containing one character
# "Hello"    -> String containing five characters
# "12345"    -> String containing five digits
# "😊👍"      -> String containing two emoji characters
#
# Remember:
#
# Character = One symbol
# String = One or more characters enclosed in quotes


# Important:
# Even "1234" is a string, not an integer,
# because it is enclosed in quotation marks.


# ---------------------------
# Multiline Strings
# ---------------------------

text = """Python
Programming
Language"""

print(text)
# Output:
# Python
# Programming
# Language


# ---------------------------
# Checking String Type
# ---------------------------

name = "John Smith"

print(type(name))
# Output:
# <class 'str'>


# ============================================================
# 4. FUNCTIONS AND METHODS
# ============================================================

# Function:
#
# A function is a reusable block of code that performs
# a particular task.
#
# General-purpose functions can be called directly by name.


print("Hello")
# Output:
# Hello

print(len("Python"))
# Output:
# 6

print(type(10))
# Output:
# <class 'int'>


# Common built-in functions:
#
# print()
# len()
# type()
# input()
# abs()
# max()
# min()
# sum()


# ---------------------------
# Methods
# ---------------------------

# A method is a function associated with an object.
#
# Methods are commonly called using dot notation:
#
# object.method()


name = "John"

print(name.upper())
# Output:
# JOHN

print(name.lower())
# Output:
# john

print(name.replace("J", "K"))
# Output:
# Kohn


# A method is called on an object:

name.upper()          # Correct
"python".upper()      # Correct

# Calling a string method without an object is incorrect:
#
# upper()
#
# NameError: name 'upper' is not defined


# Easy way to remember:
#
# Function:
# print()
# len()
# type()
# input()
#
# Method:
# text.upper()
# text.lower()
# text.split()
# numbers.append()


# ============================================================
# 5. STRING FUNCTIONS
# ============================================================

# Strings support built-in functions, operators and methods.
#
# Functions:
# General-purpose functions.
#
# Operators:
# Symbols used to perform operations.
#
# Methods:
# Functions associated with string objects.


# ---------------------------
# len()
# ---------------------------

# Returns the number of characters in a string.
#
# Spaces and punctuation are also counted.

text = "Python"

print(len(text))
# Output:
# 6


text = "Hello World!"

print(len(text))
# Output:
# 12


# ---------------------------
# ord()
# ---------------------------

# Returns the Unicode code point of a single character.

print(ord("A"))
# Output:
# 65


# ---------------------------
# chr()
# ---------------------------

# Returns the character represented by a Unicode code point.

print(chr(65))
# Output:
# A


# ============================================================
# 6. STRING OPERATORS
# ============================================================


# ---------------------------
# Concatenation (+)
# ---------------------------

# Joins two or more strings together.

first_name = "John"
last_name = "Smith"

print(first_name + " " + last_name)
# Output:
# John Smith


# ---------------------------
# Repetition (*)
# ---------------------------

# Repeats a string a specified number of times.

print("Hi " * 3)
# Output:
# Hi Hi Hi


# ---------------------------
# String Indexing
# ---------------------------

# Indexing accesses an individual character.
#
# Positive indexing starts from 0 and moves left to right.
#
# String:  P  y  t  h  o  n
# Index:   0  1  2  3  4  5


word = "Python"

print(word[0])
# Output:
# P

print(word[3])
# Output:
# h


# ---------------------------
# Negative Indexing
# ---------------------------

# Negative indexing starts from -1 and moves right to left.
#
# String:  P   y   t   h   o   n
# Index:  -6  -5  -4  -3  -2  -1


print(word[-1])
# Output:
# n

print(word[-2])
# Output:
# o

print(word[-6])
# Output:
# P


# ---------------------------
# String Slicing
# ---------------------------

# Slicing extracts a portion of a sequence.
#
# Syntax:
#
# string[start : stop : step]
#
# start -> Index where slicing begins.
# stop  -> Index where slicing ends (excluded).
# step  -> Number of positions to move at a time.


name = "Python"

print(name[2:5])
# Output:
# tho

print(name[2:])
# Output:
# thon

print(name[:])
# Output:
# Python

print(name[:5])
# Output:
# Pytho


# Important:
#
# Start index is included.
# Stop index is excluded.


# ---------------------------
# Membership Operators
# ---------------------------

# in     -> Checks whether a substring exists.
# not in -> Checks whether a substring does not exist.


name = "John Smith"

print("John" in name)
# Output:
# True

print("mith" in name)
# Output:
# True

print("abc" in name)
# Output:
# False

print("Smith" in name)
# Output:
# True

print("Ali" not in name)
# Output:
# True


# ---------------------------
# String Comparison Operators
# ---------------------------

# Strings support:
#
# ==
# !=
# <
# >
# <=
# >=
#
# Python compares strings lexicographically,
# using Unicode code points.


print("apple" == "apple")
# Output:
# True

print("A" == "a")
# Output:
# False

print("apple" < "banana")
# Output:
# True


# ============================================================
# 7. STRING METHODS
# ============================================================

# String methods belong to string objects.
#
# Important:
# Strings are immutable.
# String methods that appear to modify a string return
# a new string rather than changing the original object.


# ---------------------------
# Case Conversion Methods
# ---------------------------


# upper()
# Converts all letters to uppercase.

text = "python"

print(text.upper())
# Output:
# PYTHON


# lower()
# Converts all letters to lowercase.

text = "PYTHON"

print(text.lower())
# Output:
# python


# title()
# Converts the first character of each word to uppercase.

text = "python programming"

print(text.title())
# Output:
# Python Programming


# capitalize()
# Converts the first character of the string to uppercase
# and the remaining characters to lowercase.

text = "python programming"

print(text.capitalize())
# Output:
# Python programming


# ---------------------------
# Removing Characters
# ---------------------------

# strip()  -> Removes specified characters from both ends.
# lstrip() -> Removes specified characters from the left.
# rstrip() -> Removes specified characters from the right.
#
# If no argument is provided, whitespace is removed.


text = "$Python$"

print(text.strip("$"))
# Output:
# Python

print(text.lstrip("$"))
# Output:
# Python$

print(text.rstrip("$"))
# Output:
# $Python


# ---------------------------
# replace()
# ---------------------------

# Replaces occurrences of a substring with another substring.

text = "I like Java"

print(text.replace("Java", "Python"))
# Output:
# I like Python

text1 = "He is a student"

print (text1.replace("student", "teacher"))
# output:
# He is a teacher

food = "I love pizza"

print (food.replace("pizza", "burger"))
# output:
# I love burger

# ---------------------------
# count()
# ---------------------------

# Returns the number of non-overlapping occurrences
# of a substring.

text = "banana"

print(text.count("a"))
# Output:
# 3

print(text.count("an"))
# Output:
# 2

# Important:
# count("") returns len(string) + 1.

text = "Python"

print(text.count(""))
# Output:
# 7


# ---------------------------
# startswith()
# ---------------------------

# Checks whether a string starts with a specified prefix.

text = "Python"

print(text.startswith("Py"))
# Output:
# True


# ---------------------------
# split()
# ---------------------------

# Splits a string into a list of substrings.
#
# The separator is optional.
# If omitted, consecutive whitespace is treated as a separator.

text = "Apple,Banana,Mango"

print(text.split(","))
# Output:
# ['Apple', 'Banana', 'Mango']


text = "Python Programming Language"

print(text.split())
# Output:
# ['Python', 'Programming', 'Language']


# ---------------------------
# join()
# ---------------------------

# Joins strings from an iterable into a single string.
#
# The string on which join() is called acts as the separator.


fruits = ["Apple", "Banana", "Mango"]

print(", ".join(fruits))
# Output:
# Apple, Banana, Mango


# ---------------------------
# Validation Methods
# ---------------------------


# isalpha()
# Returns True if all characters are alphabetic
# and the string is not empty.

text = "Python"

print(text.isalpha())
# Output:
# True


# isdigit()
# Returns True if all characters are digits
# and the string is not empty.

number = "12345"

print(number.isdigit())
# Output:
# True

# Important:
# The value must be a string.
#
# "12345".isdigit() -> True
#
# 12345.isdigit() is invalid syntax because
# 12345 is an integer, not a string.


# isalnum()
# Returns True if all characters are alphabetic
# or numeric and the string is not empty.

mix = "Python123"

print(mix.isalnum())
# Output:
# True



# ============================================================
# 8. LISTS (list)
# ============================================================

# A list is a built-in Python data type used to store
# an ordered collection of elements.
#
# Lists are:
#
# 1. Mutable
# 2. Ordered
# 3. Indexed
# 4. Able to contain duplicate elements
# 5. Able to contain different data types
# 6. Dynamic and resizable


# ---------------------------
# Characteristics of Lists
# ---------------------------

# Mutable:
# Elements can be changed, added or removed.

# Ordered:
# Elements maintain their insertion order.

# Indexed:
# Elements can be accessed using positive and negative indexes.

# Duplicate values:
# The same element can appear more than once.

# Heterogeneous:
# A list can store different data types.

# Dynamic:
# A list can grow or shrink during program execution.

# ---------------------------
# Creating Lists
# ---------------------------


# 1. Using Square Brackets

a = [1, 2, 3]

print(a)
# Output:
# [1, 2, 3]


b = ["apple", "banana"]

print(b)
# Output:
# ['apple', 'banana']


c= ["apple", 1, 1.5, True]

print (c)
# Output:
# ["apple", 1, 1.5, True]


# Empty list:

numbers = []

print(numbers)
# Output:
# []


# 2. Using list() Constructor

# list() creates a list from an iterable.

a = list((1, 2, 3, "apple", 4.5))

print(a)
# Output:
# [1, 2, 3, 'apple', 4.5]


# Converting a string into a list:

b = list("GFG")

print(b)
# Output:
# ['G', 'F', 'G']


# Empty list using list():

numbers = list()

print(numbers)
# Output:
# []


# 3. Creating Lists with Repeated Elements

a = [2] * 5
b = [0] * 7

print(a)
# Output:
# [2, 2, 2, 2, 2]

print(b)
# Output:
# [0, 0, 0, 0, 0, 0, 0]


# ============================================================
# 9. LIST ELEMENTS
# ============================================================

# The individual values stored inside a list are called
# elements or items.
#
# Elements are separated by commas.


numbers = [10, 20, 30, 40]

# Elements:
# 10, 20, 30, 40


# ---------------------------
# Homogeneous Lists
# ---------------------------

# A homogeneous list contains elements of the same data type.

numbers = [10, 20, 30, 40]

names = ["John", "Smith", "Alex"]


# ---------------------------
# Heterogeneous Lists
# ---------------------------

# A heterogeneous list contains elements of different data types.

data = [10, "Python", 3.5, True]


# ---------------------------
# Duplicate Elements
# ---------------------------

# Lists allow duplicate values.

numbers = [10, 20, 10, 30, 20]

print(numbers)
# Output:
# [10, 20, 10, 30, 20]

# Duplicate values are separate elements with separate indexes.


# ---------------------------
# Nested Lists
# ---------------------------

# A nested list contains another list as an element.

a = [[1, 2], [3, 4]]

print(a)
# Output:
# [[1, 2], [3, 4]]


# ============================================================
# 10. LIST INDEXING
# ============================================================

a = ["A", "B", "C", "D", "E"]


# Positive indexing:
#
# Elements:  A  B  C  D  E
# Indexes:   0  1  2  3  4

print(a[0])
# Output:
# A

print(a[2])
# Output:
# C

print(a[4])
# Output:
# E


# Negative indexing:
#
# Elements:  A   B   C   D   E
# Indexes:  -5  -4  -3  -2  -1

print(a[-1])
# Output:
# E

print(a[-3])
# Output:
# C

print(a[-5])
# Output:
# A


# General syntax:
#
# list_name[index]


numbers = [10, 20, 30, 40, 50]

print(numbers[1])
# Output:
# 20


# Important:
# Accessing an invalid index raises IndexError.



# ============================================================
# 11. LIST SLICING
# ============================================================

# Slicing extracts a portion of a list.
#
# Syntax:
#
# list[start : stop : step]
#
# start -> Index where slicing begins.
# stop  -> Index where slicing ends (excluded).
# step  -> Number of positions to move at a time.


fruits = ["apple", "banana", "cherry", "orange", "mango"]


# Basic slicing:

print(fruits[1:4])
# Output:
# ['banana', 'cherry', 'orange']


# Omitting start:

print(fruits[:3])
# Output:
# ['apple', 'banana', 'cherry']


# Omitting stop:

print(fruits[2:])
# Output:
# ['cherry', 'orange', 'mango']


# Omitting both:

print(fruits[:])
# Output:
# ['apple', 'banana', 'cherry', 'orange', 'mango']


# Using step:

print(fruits[0:5:2])
# Output:
# ['apple', 'cherry', 'mango']
#
# Indexes selected:
# 0 -> 2 -> 4


# Negative step:

print(fruits[::-1])
# Output:
# ['mango', 'orange', 'cherry', 'banana', 'apple']

# A negative step moves through the list backward.



# ============================================================
# 12. MODIFYING LIST ELEMENTS
# ============================================================

# Lists are mutable.
# Therefore, existing elements can be changed.


# ---------------------------
# Modifying One Element
# ---------------------------

a = [10, 20, 30, 40, 50]

a[1] = 25

print(a)
# Output:
# [10, 25, 30, 40, 50]


# ---------------------------
# Modifying Multiple Elements
# ---------------------------

# Slicing can replace multiple elements.

fruits = ["apple", "banana", "cherry", "orange"]

fruits[1:3] = ["mango", "grape"]

print(fruits)
# Output:
# ['apple', 'mango', 'grape', 'orange']

# Index 1: banana -> mango
# Index 2: cherry -> grape


# ============================================================
# 13. ADDING ELEMENTS TO LISTS
# ============================================================


# ---------------------------
# append()
# ---------------------------

# Adds one element at the end of the list.

a = [1, 2]

a.append(3)

print(a)
# Output:
# [1, 2, 3]


# ---------------------------
# insert()
# ---------------------------

# Adds an element at a specified position.

a = [1, 3]

a.insert(1, 2)

print(a)
# Output:
# [1, 2, 3]


# ---------------------------
# extend()
# ---------------------------

# Adds multiple elements from an iterable.

a = [1, 2]

a.extend([3, 4])

print(a)
# Output:
# [1, 2, 3, 4]


# ---------------------------
# Concatenation (+)
# ---------------------------

# Combines two lists and creates a new list.

list1 = [1, 2]
list2 = [3, 4]

result = list1 + list2

print(result)
# Output:
# [1, 2, 3, 4]


# ============================================================
# 14. REMOVING ELEMENTS FROM LISTS
# ============================================================


# ---------------------------
# remove()
# ---------------------------

# Removes the first occurrence of the specified value.

a = [1, 2, 3, 2]

a.remove(2)

print(a)
# Output:
# [1, 3, 2]


# ---------------------------
# pop()
# ---------------------------

# Removes and returns an element.
#
# If no index is specified, the last element is removed.

a = [1, 2, 3]

removed = a.pop()

print(a)
# Output:
# [1, 2]

print(removed)
# Output:
# 3


# Removing an element using an index:

a = [10, 20, 30, 40]

x = a.pop(2)

print(a)
# Output:
# [10, 20, 40]

print(x)
# Output:
# 30


# ---------------------------
# del Statement
# ---------------------------

# Deletes an element at a specified index.

a = [1, 2, 3]

del a[1]

print(a)
# Output:
# [1, 3]


# Deleting a range:

numbers = [10, 20, 30, 40, 50]

del numbers[1:4]

print(numbers)
# Output:
# [10, 50]


# del can also delete the variable itself.


# ---------------------------
# clear()
# ---------------------------

# Removes all elements from a list.
#
# Important:
# clear() returns None, not an empty list.

a = [1, 2, 3]

result = a.clear()

print(a)
# Output:
# []

print(result)
# Output:
# None



# ============================================================
# 15. BUILT-IN FUNCTIONS FOR LISTS
# ============================================================

# These are general-purpose Python built-in functions.
# They are called directly, not using dot notation.


# ---------------------------
# len()
# ---------------------------

# Returns the number of elements.

numbers = [10, 20, 30, 40]

print(len(numbers))
# Output:
# 4


# ---------------------------
# max()
# ---------------------------

# Returns the largest element.

numbers = [10, 25, 7, 40]

print(max(numbers))
# Output:
# 40


# ---------------------------
# min()
# ---------------------------

# Returns the smallest element.

numbers = [10, 25, 7, 40]

print(min(numbers))
# Output:
# 7

# ---------------------------
# sum()
# ---------------------------

# Returns the sum of numeric elements.

numbers = [10, 20, 30, 40]

print(sum(numbers))
# Output:
# 100


# ---------------------------
# sorted()
# ---------------------------

# Returns a new sorted list.
# It does not change the original list.

numbers = [30, 10, 40, 20]

result = sorted(numbers)

print(result)
# Output:
# [10, 20, 30, 40]

print(numbers)
# Output:
# [30, 10, 40, 20]


# ---------------------------
# list()
# ---------------------------

# Creates a list from an iterable.

text = "Python"

letters = list(text)

print(letters)
# Output:
# ['P', 'y', 't', 'h', 'o', 'n']


# Another example:

numbers = list(range(1, 5))

print(numbers)
# Output:
# [1, 2, 3, 4]


# Important:
# Built-in functions:
# len(numbers)
# max(numbers)
# min(numbers)
# sum(numbers)
# sorted(numbers)
# list("Python")
#
# List methods:
# numbers.append(10)
# numbers.remove(20)



# ============================================================
# 16. SEARCHING IN A LIST
# ============================================================


# ---------------------------
# in Operator
# ---------------------------

# Checks whether an element exists in a list.

fruits = ["apple", "banana", "orange"]

print("banana" in fruits)
# Output:
# True


# ---------------------------
# not in Operator
# ---------------------------

# Checks whether an element does not exist in a list.

print("mango" not in fruits)
# Output:
# True


# ---------------------------
# index()
# ---------------------------

# Returns the index of the first occurrence of a value.

fruits = ["apple", "banana", "orange"]

print(fruits.index("banana"))
# Output:
# 1


# ---------------------------
# count()
# ---------------------------

# Returns the number of times a value appears.

fruits = ["apple", "banana", "orange", "banana"]

print(fruits.count("banana"))
# Output:
# 2


# ============================================================
# 17. COPYING LISTS
# ============================================================

# copy() creates a shallow copy of a list.
#
# The original list and copied list are separate list objects.


numbers = [1, 2, 3]

new_numbers = numbers.copy()

new_numbers[0] = 100

print(numbers)
# Output:
# [1, 2, 3]

print(new_numbers)
# Output:
# [100, 2, 3]


# Important:
# copy() is a shallow copy.
# For nested lists, inner mutable objects are still shared.


# ============================================================
# 18. ITERATING OVER LISTS
# ============================================================

# Iteration means accessing elements one by one,
# usually using a loop.


# ---------------------------
# Using a for Loop
# ---------------------------

fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

# Output:
# apple
# banana
# cherry


# During iteration:
#
# fruit = "apple"
# fruit = "banana"
# fruit = "cherry"


# ---------------------------
# Using enumerate()
# ---------------------------

# enumerate() provides both the index and the element.

fruits = ["apple", "banana", "orange"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

# Output:
# 0 apple
# 1 banana
# 2 orange


# ---------------------------
# Using a while Loop
# ---------------------------

# A while loop can iterate through a list using indexes.

fruits = ["apple", "banana", "orange"]

i = 0

while i < len(fruits):
    print(fruits[i])
    i += 1

# Output:
# apple
# banana
# orange


# ============================================================
# 19. NESTED LISTS
# ============================================================

# A nested list is a list containing one or more lists.
#
# Nested lists can represent matrices and tabular data.


a = [[1, 2], [3, 4]]

print(a[0])
# Output:
# [1, 2]

print(a[1][0])
# Output:
# 3


# Explanation:
#
# a[0]    -> First inner list
# a[1]    -> Second inner list
# a[1][0] -> First element of the second inner list


# Even this is a nested list:

a = [[1, 2]]

print(a)
# Output:
# [[1, 2]]


# ============================================================
# 20. LIST COMPREHENSION
# ============================================================

# List comprehension is a concise way to create a new list
# from an existing iterable.
#
# Basic syntax:
#
# [expression for item in iterable]


# ---------------------------
# Basic List Comprehension
# ---------------------------

numbers = [1, 2, 3, 4]

squares = [number ** 2 for number in numbers]

print(squares)
# Output:
# [1, 4, 9, 16]


# ---------------------------
# Using an Expression
# ---------------------------

numbers = [1, 2, 3, 4]

doubled = [number * 2 for number in numbers]

print(doubled)
# Output:
# [2, 4, 6, 8]


# ---------------------------
# List Comprehension with if
# ---------------------------

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [
    number for number in numbers if number % 2 == 0
]

print(even_numbers)
# Output:
# [2, 4, 6]


# ---------------------------
# List Comprehension with if-else
# ---------------------------

numbers = [1, 2, 3, 4]

result = [
    "even" if number % 2 == 0 else "odd"
    for number in numbers
]

print(result)
# Output:
# ['odd', 'even', 'odd', 'even']


# ============================================================
# 21. TUPLES (tuple)
# ============================================================

# A tuple is an ordered, indexed and immutable collection.
#
# Characteristics:
#
# 1. Ordered
# 2. Indexed
# 3. Heterogeneous
# 4. Allows duplicate elements
# 5. Immutable
#
# Unlike lists, tuple elements cannot be reassigned,
# added or removed after creation.
#
# Note:
# A tuple can contain mutable objects, such as a list.
# Those inner objects may still be modified.


# ---------------------------
# Creating Tuples
# ---------------------------

# Using parentheses:

numbers = (10, 20, 30)

print(numbers)
# Output:
# (10, 20, 30)


# Parentheses are not required.
# The comma makes the tuple.

numbers = 10, 20, 30

print(type(numbers))
# Output:
# <class 'tuple'>


# ---------------------------
# Empty Tuple
# ---------------------------

tup = ()

print(tup)
# Output:
# ()


# ---------------------------
# Single-Element Tuple
# ---------------------------

# A trailing comma is required.

x = (10,)

print(type(x))
# Output:
# <class 'tuple'>


# Without the comma:

x = (10)

print(type(x))
# Output:
# <class 'int'>


# ---------------------------
# Tuple from a String
# ---------------------------

tup = tuple("Geeks")

print(tup)
# Output:
# ('G', 'e', 'e', 'k', 's')


# ---------------------------
# Tuple from a List
# ---------------------------

li = [1, 2, 4, 5, 6]

print(tuple(li))
# Output:
# (1, 2, 4, 5, 6)


# ---------------------------
# Tuple with Mixed Data Types
# ---------------------------

tup = (5, "Welcome", 7.5, True, [1, 2, 3], {"key": "value"})

print(tup)
# Output:
# (5, 'Welcome', 7.5, True, [1, 2, 3], {'key': 'value'})


# ============================================================
# 22. ACCESSING TUPLE ELEMENTS
# ============================================================

# Tuple elements are accessed using indexes.
# Positive indexing starts from 0.
# Negative indexing starts from -1.


fruits = ("apple", "banana", "orange")

print(fruits[0])
# Output:
# apple

print(fruits[-1])
# Output:
# orange



# ============================================================
# 23. TUPLE PACKING AND UNPACKING
# ============================================================

# ---------------------------
# Tuple Packing
# ---------------------------

# Packing means combining multiple values into one tuple.

person = "John Smith", 25, "Python"

print(person)
# Output:
# ('John Smith', 25, 'Python')

# Parentheses are optional.
# Commas create the tuple.


# ---------------------------
# Tuple Unpacking
# ---------------------------

# Unpacking means assigning tuple elements to separate variables.

person = ("John Smith", 25, "Python")

name, age, language = person

print(name)
# Output:
# John Smith

print(age)
# Output:
# 25

print(language)
# Output:
# Python


# Important:
# The number of variables must normally match
# the number of elements.


a, b, c = (1, 2, 3)

# Correct


# The following would produce ValueError:
#
# a, b = (1, 2, 3)


# ---------------------------
# Extended Unpacking
# ---------------------------

# * collects multiple remaining elements into a list.

numbers = (1, 2, 3, 4, 5)

a, *b = numbers

print(a)
# Output:
# 1

print(b)
# Output:
# [2, 3, 4, 5]


# Key idea:
#
# Packing:
# Multiple values -> One tuple
#
# Unpacking:
# One tuple -> Multiple variables


# ============================================================
# 24. BUILT-IN FUNCTIONS FOR TUPLES
# ============================================================


# len()

numbers = (10, 20, 30, 40)

print(len(numbers))
# Output:
# 4

# max()

numbers = (10, 30, 20)

print(max(numbers))
# Output:
# 30


# min()

numbers = (10, 30, 20)

print(min(numbers))
# Output:
# 10


# sum()

numbers = (10, 20, 30)

print(sum(numbers))
# Output:
# 60


# sorted()
# Returns a sorted list, not a tuple.

numbers = (30, 10, 20)

print(sorted(numbers))
# Output:
# [10, 20, 30]


# tuple()
# Creates a tuple from an iterable.

numbers = tuple([1, 2, 3])

print(numbers)
# Output:
# (1, 2, 3)


# ============================================================
# 25. TUPLE OPERATIONS
# ============================================================


# ---------------------------
# Concatenation (+)
# ---------------------------

a = (1, 2)
b = (3, 4)

print(a + b)
# Output:
# (1, 2, 3, 4)


# ---------------------------
# Repetition (*)
# ---------------------------

a = (1, 2)

print(a * 3)
# Output:
# (1, 2, 1, 2, 1, 2)


# ---------------------------
# Membership (in)
# ---------------------------

print(2 in (1, 2, 3))
# Output:
# True


# ---------------------------
# Membership (not in)
# ---------------------------

print(5 not in (1, 2, 3))
# Output:
# True


# ---------------------------
# Indexing
# ---------------------------

a = ("a", "b", "c")

print(a[1])
# Output:
# b


# ---------------------------
# Slicing
# ---------------------------

a = (10, 20, 30, 40)

print(a[1:3])
# Output:
# (20, 30)


# Important:
# Operations that produce modified sequences create new tuples.
# They do not modify the original tuple.


# ============================================================
# 26. TUPLE METHODS
# ============================================================

# Tuples have only two built-in methods:
#
# 1. count()
# 2. index()


# ---------------------------
# count()
# ---------------------------

# Returns the number of times a value appears.

numbers = (1, 2, 2, 3, 2)

print(numbers.count(2))
# Output:
# 3


# ---------------------------
# index()
# ---------------------------

# Returns the index of the first occurrence.

numbers = (10, 20, 30, 20)

print(numbers.index(20))
# Output:
# 1


# Remember:
#
# count() -> Counts occurrences.
# index() -> Finds the first position.


# Tuples do not have methods such as:
#
# append()
# remove()
# sort()
# reverse()
#
# because tuples are immutable.


# ============================================================
# 27. LIST AND TUPLE CONVERSION
# ============================================================


# ---------------------------
# Tuple to List
# ---------------------------

# Use list().

numbers = (1, 2, 3)

numbers_list = list(numbers)

print(numbers_list)
# Output:
# [1, 2, 3]

# The resulting list is mutable.


# ---------------------------
# List to Tuple
# ---------------------------

# Use tuple().

numbers = [1, 2, 3]

numbers_tuple = tuple(numbers)

print(numbers_tuple)
# Output:
# (1, 2, 3)

# another example

fruits = ["Apple", "Banana", "Orange"]

fruits_tuple = tuple(fruits)

# Output:

# (Apple, Banana, Orange)

# The resulting tuple is immutable.


# Why convert?
#
# Tuple -> List:
# When modification is required.
#
# List -> Tuple:
# When an immutable sequence is preferred.


# ============================================================
# 28. SETS (set)
# ============================================================

# A set is a built-in Python data type used to store
# a collection of unique elements.
#
# Characteristics:
#
# 1. Contains unique elements.
# 2. Unordered.
# 3. Mutable.
# 4. Does not support indexing or slicing.
# 5. Supports fast membership testing.
# 6. Uses hashing internally.
#
# Set elements must be hashable.


# ---------------------------
# Creating a Set
# ---------------------------

numbers = {1, 2, 3, 2, 1}

print(numbers)
# Output contains:
# {1, 2, 3}
#
# Duplicate elements are automatically removed.
# The displayed order may differ.


# ---------------------------
# Creating an Empty Set
# ---------------------------

s = set()

print(s)
# Output:
# set()


# Important:
# {} creates an empty dictionary, not an empty set.


# ---------------------------
# Creating a Set using set()
# ---------------------------

s = set(["a", "b", "c"])

print(sorted(s))
# Output:
# ['a', 'b', 'c']


# set() removes duplicate values:

s = set([1, 2, 2, 3, 3])

print(sorted(s))
# Output:
# [1, 2, 3]


# Note:
# A set is unordered.
# Do not rely on its printed or iteration order.


# ============================================================
# 29. HOMOGENEOUS AND HETEROGENEOUS COLLECTIONS
# ============================================================

# Lists, tuples and sets can contain both homogeneous
# and heterogeneous elements.


# ---------------------------
# Homogeneous Collections
# ---------------------------

my_list = [10, 20, 30]
my_tuple = (10, 20, 30)
my_set = {10, 20, 30}


# ---------------------------
# Heterogeneous Collections
# ---------------------------

my_list = [10, "hello", 3.5]
my_tuple = (10, "hello", 3.5)
my_set = {10, "hello", 3.5}

# Note:
# Set elements must be hashable.
# Mutable objects such as lists and dictionaries
# cannot be placed directly inside a set.


# ============================================================
# 30. SET METHODS
# ============================================================


# ---------------------------
# add()
# ---------------------------

# Adds one element to a set.
# If the element already exists, nothing changes.

s = {"a", "b", "c"}

s.add("d")

print(sorted(s))
# Output:
# ['a', 'b', 'c', 'd']


# ---------------------------
# update()
# ---------------------------

# Adds elements from one or more iterables.

s = {1, 2, 3}

s.update({4, 5})

print(sorted(s))
# Output:
# [1, 2, 3, 4, 5]


# It also accepts a list:

s = {1, 2, 3}

s.update([4, 5, 6])

print(sorted(s))
# Output:
# [1, 2, 3, 4, 5, 6]


# ---------------------------
# union()
# ---------------------------

# Returns a new set containing all unique elements
# from both sets.

a = {"x", "y"}
b = {"y", "z"}

u = a.union(b)

print(sorted(u))
# Output:
# ['x', 'y', 'z']


# ---------------------------
# intersection()
# ---------------------------

# Returns the elements common to both sets.

a = {1, 2, 3}
b = {2, 3, 4}

i = a.intersection(b)

print(sorted(i))
# Output:
# [2, 3]


# ---------------------------
# difference()
# ---------------------------

# Returns elements in the first set that are not in the second.

a = {1, 2, 3}
b = {2, 3, 4}

d = a.difference(b)

print(sorted(d))
# Output:
# [1]


# Direction matters:

print(sorted(b.difference(a)))
# Output:
# [4]


# ---------------------------
# remove()
# ---------------------------

# Removes a specified element.
#
# If the element does not exist, KeyError is raised.

s = {1, 2, 3}

s.remove(2)

print(sorted(s))
# Output:
# [1, 3]


# ---------------------------
# discard()
# ---------------------------

# Removes a specified element if it exists.
#
# If the element does not exist, no error is raised.

s = {1, 2, 3}

s.discard(2)
s.discard(10)

print(sorted(s))
# Output:
# [1, 3]


# ---------------------------
# pop()
# ---------------------------

# Removes and returns an arbitrary element.
#
# A set is unordered, so we cannot choose which element
# will be removed.

s = {10, 20, 30}

removed = s.pop()

print("Removed:", removed)
print("Remaining:", sorted(s))

# Possible output:
# Removed: 10
# Remaining: [20, 30]
#
# The actual removed element may differ.


# ---------------------------
# clear()
# ---------------------------

# Removes all elements.
# The set object still exists.

s = {1, 2, 3}

s.clear()

print(s)
# Output:
# set()


# ---------------------------
# copy()
# ---------------------------

# Creates a shallow copy of a set.

s = {1, 2, 3}

new_s = s.copy()

new_s.add(4)

print(sorted(s))
# Output:
# [1, 2, 3]

print(sorted(new_s))
# Output:
# [1, 2, 3, 4]


# ---------------------------
# del Statement
# ---------------------------

# del removes the variable reference.
# It does not empty the set.

s = {1, 2, 3}

del s

# Accessing s now would raise NameError.


# ============================================================
# 31. BUILT-IN FUNCTIONS USED WITH SETS
# ============================================================


# ---------------------------
# len()
# ---------------------------

s = {10, 20, 30, 40}

print(len(s))
# Output:
# 4


# ---------------------------
# max()
# ---------------------------

s = {10, 20, 30, 40}

print(max(s))
# Output:
# 40


# ---------------------------
# min()
# ---------------------------

s = {10, 20, 30, 40}

print(min(s))
# Output:
# 10


# ---------------------------
# sum()
# ---------------------------

s = {10, 20, 30, 40}

print(sum(s))
# Output:
# 100


# ---------------------------
# sorted()
# ---------------------------

# Returns a list in sorted order, not a set.

s = {40, 10, 30, 20}

print(sorted(s))
# Output:
# [10, 20, 30, 40]


# ---------------------------
# any()
# ---------------------------

# Returns True if at least one element is truthy.

s = {0, 0, 5}

print(any(s))
# Output:
# True


# ---------------------------
# all()
# ---------------------------

# Returns True if all elements are truthy.

s = {1, 2, 3}

print(all(s))
# Output:
# True


s = {1, 0, 3}

print(all(s))
# Output:
# False


# ---------------------------
# set()
# ---------------------------

# Converts an iterable into a set.

s = set([1, 2, 2, 3])

print(sorted(s))
# Output:
# [1, 2, 3]


# ============================================================
# 32. SET OPERATORS
# ============================================================

# Sets and frozensets support the following operations.


a = {1, 2, 3}
b = {2, 3, 4}


# ---------------------------
# Membership
# ---------------------------

print(2 in a)
# Output:
# True

print(5 not in a)
# Output:
# True


# ---------------------------
# Equality
# ---------------------------

print({1, 2, 3} == {3, 2, 1})
# Output:
# True

print({1, 2} != {1, 2, 3})
# Output:
# True


# Set equality does not depend on element order.


# ---------------------------
# Subset (<=)
# ---------------------------

# a <= b means a is a subset of b.

a = {1, 2}
b = {1, 2, 3}

print(a <= b)
# Output:
# True


# ---------------------------
# Proper Subset (<)
# ---------------------------

# A is a proper subset of B when:
# Every element of A is in B, and A is not equal to B.

print(a < b)
# Output:
# True


# ---------------------------
# Superset (>=)
# ---------------------------

# a >= b means a is a superset of b.

print(b >= a)
# Output:
# True


# ---------------------------
# Proper Superset (>)
# ---------------------------

print(b > a)
# Output:
# True


# ---------------------------
# Union (|)
# ---------------------------

print(sorted(a | b))
# Output:
# [1, 2, 3]


# ---------------------------
# Intersection (&)
# ---------------------------

print(sorted(a & b))
# Output:
# [1, 2]


# ---------------------------
# Difference (-)
# ---------------------------

print(sorted(a - b))
# Output:
# []


# ---------------------------
# Symmetric Difference (^)
# ---------------------------

# Returns elements present in either set but not in both.

print(sorted(a ^ b))
# Output:
# [3]

# another Example of symmetric Difference

x = {"apple", "banana","orange"}

y = {"apple"}

print (sorted(x ^ y))

# Output:

# [banana , orange]



# ============================================================
# 33. HASHING AND HASH COLLISIONS
# ============================================================

# Python sets and dictionaries use hash tables internally.
#
# Hashing is a technique that uses a hash function to produce
# a hash value for an object.
#
# Hash values help hash tables locate stored elements efficiently.
#
# Important components:
#
# 1. Data / Key
# 2. Hash Function
# 3. Hash Value
# 4. Hash Table


# ---------------------------
# Example of a Simplified Hash Function
# ---------------------------

# For teaching purposes, suppose we use:
#
# hash function = key % 10
#
# This is a simplified example, not Python's actual
# built-in hash algorithm.


key1 = 27
key2 = 37

print(key1 % 10)
# Output:
# 7

print(key2 % 10)
# Output:
# 7


# Both keys map to the same index.
# This is called a HASH COLLISION.


# ---------------------------
# What is a Collision?
# ---------------------------

# A collision occurs when two or more different keys
# are mapped to the same hash-table location.


# Example:
#
# 27 % 10 = 7
# 37 % 10 = 7
#
# Both map to index 7.


# ---------------------------
# Separate Chaining
# ---------------------------

# Separate chaining is one general technique for
# resolving collisions in hash tables.
#
# In this technique, multiple elements mapped to the
# same index are stored together, often in a linked list.
#
# Example:
#
# Hash function = key % 5
# Elements = 12, 15, 22, 25, 37
#
# Index 0:
# 15 -> 25
#
# Index 2:
# 12 -> 22 -> 37
#
# Important:
# Separate chaining is a general hash-table technique.
# It should not be assumed to describe the internal
# implementation of Python's built-in set.


# ============================================================
# 34. FROZEN SETS (frozenset)
# ============================================================

# A frozenset is an immutable version of a set.
#
# Once created, its elements cannot be added or removed.
#
# It is created using the frozenset() constructor.


# ---------------------------
# Normal Set
# ---------------------------

s = set(["a", "b", "c"])

s.add("d")

print(sorted(s))
# Output:
# ['a', 'b', 'c', 'd']


s.remove("b")

print(sorted(s))
# Output:
# ['a', 'c', 'd']


# ---------------------------
# Frozen Set
# ---------------------------

fs = frozenset(["e", "f", "g"])

print(sorted(fs))
# Output:
# ['e', 'f', 'g']


# frozenset does not have add() or remove() methods.


# Demonstrating add() error safely:

try:
    fs.add("h")
except AttributeError as error:
    print(type(error).__name__, error)

# Output:
# AttributeError 'frozenset' object has no attribute 'add'


# Demonstrating remove() error safely:

try:
    fs.remove("f")
except AttributeError as error:
    print(type(error).__name__, error)

# Output:
# AttributeError 'frozenset' object has no attribute 'remove'


# ============================================================
# 35. DICTIONARIES (dict)
# ============================================================

# A dictionary is a mutable and ordered data structure
# that stores information in key-value pairs.
#
# Characteristics:
#
# 1. Mutable
# 2. Ordered (insertion order is preserved)
# 3. Stores key-value pairs
# 4. Keys must be unique
# 5. Keys must be hashable
# 6. Values can have any data type
# 7. Values can be duplicated
#
# Dictionaries are useful when data needs to be accessed
# using meaningful keys instead of numeric indexes.
#
# Important:
# Keys must be hashable, not simply immutable.
# Strings, numbers and suitable tuples can be dictionary keys.
# Lists and dictionaries cannot be used as dictionary keys.


# ---------------------------
# Creating a Dictionary
# ---------------------------


# 1. Using Curly Braces {}

student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}

print(student)
# Output:
# {'name': 'John Smith', 'age': 20, 'grade': 'A'}


# Key-value pairs:
#
# key: value
#
# Each pair is separated by a comma.
# The key and value are separated by a colon.


# ---------------------------
# Creating an Empty Dictionary
# ---------------------------

student = {}

print(student)
# Output:
# {}


# Important:
# {} creates an empty dictionary, not an empty set.
#
# Empty set:
# s = set()


# ---------------------------
# Using dict() Constructor
# ---------------------------

student = dict(name="John Smith", age=20, grade="A")

print(student)
# Output:
# {'name': 'John Smith', 'age': 20, 'grade': 'A'}


# ============================================================
# 36. ACCESSING DICTIONARY ITEMS
# ============================================================


student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}


# ---------------------------
# Accessing Values Using []
# ---------------------------

# The key is placed inside square brackets.

print(student["name"])
# Output:
# John Smith

print(student["age"])
# Output:
# 20


# Important:
# If the requested key does not exist, [] raises KeyError.


# ---------------------------
# Accessing Values Using get()
# ---------------------------

# get() returns the value associated with a key.
#
# If the key does not exist, it returns None by default.


name = student.get("name")

print(name)
# Output:
# John Smith


address = student.get("address")

print(address)
# Output:
# None


# Providing a default value:

address = student.get("address", "Not Found")

print(address)
# Output:
# Not Found


# ============================================================
# 37. DICTIONARY VIEW METHODS
# ============================================================

# keys()   -> Returns a view of dictionary keys.
# values() -> Returns a view of dictionary values.
# items()  -> Returns a view of key-value pairs.


student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}


# ---------------------------
# keys()
# ---------------------------

keys = student.keys()

print(keys)
# Output:
# dict_keys(['name', 'age', 'grade'])


# ---------------------------
# values()
# ---------------------------

values = student.values()

print(values)
# Output:
# dict_values(['John Smith', 20, 'A'])


# ---------------------------
# items()
# ---------------------------

items = student.items()

print(items)
# Output:
# dict_items([('name', 'John Smith'), ('age', 20),
#             ('grade', 'A')])


# Important:
# These methods return dynamic view objects,
# not ordinary lists.




# ============================================================
# 38. DICTIONARY MODIFICATION METHODS
# ============================================================


# ---------------------------
# update()
# ---------------------------

# Adds new key-value pairs or modifies existing ones.


# Adding new items:

student = {
    "name": "John Smith",
    "age": 20
}

student.update({"grade": "A", "city": "Kabul"})

print(student)
# Output:
# {'name': 'John Smith', 'age': 20,
#  'grade': 'A', 'city': 'Kabul'}


# Updating an existing key:

student = {
    "name": "John Smith",
    "age": 20
}

student.update({"age": 21})

print(student)
# Output:
# {'name': 'John Smith', 'age': 21}


# ---------------------------
# setdefault()
# ---------------------------

# Returns the value of a key.
#
# If the key does not exist, inserts the key
# with the specified default value.


student = {
    "name": "John Smith",
    "age": 20
}

grade = student.setdefault("grade", "A")

print(grade)
# Output:
# A

print(student)
# Output:
# {'name': 'John Smith', 'age': 20, 'grade': 'A'}


# ---------------------------
# pop()
# ---------------------------

# Removes a specified key and returns its value.


student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}

age = student.pop("age")

print("Removed value:", age)
# Output:
# Removed value: 20

print("Dictionary:", student)
# Output:
# Dictionary: {'name': 'John Smith', 'grade': 'A'}


# ---------------------------
# popitem()
# ---------------------------

# Removes and returns the last inserted key-value pair.

student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}

item = student.popitem()

print("Removed item:", item)
# Output:
# Removed item: ('grade', 'A')

print("Dictionary:", student)
# Output:
# Dictionary: {'name': 'John Smith', 'age': 20}


# ---------------------------
# clear()
# ---------------------------

# Removes all key-value pairs.
# The dictionary still exists.

student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}

student.clear()

print(student)
# Output:
# {}


# ---------------------------
# copy()
# ---------------------------

# Creates a shallow copy of the dictionary.

student = {
    "name": "John Smith",
    "age": 20,
    "grade": "A"
}

student_copy = student.copy()

student_copy["age"] = 21

print("Original:", student)
# Output:
# Original: {'name': 'John Smith', 'age': 20, 'grade': 'A'}

print("Copy:", student_copy)
# Output:
# Copy: {'name': 'John Smith', 'age': 21, 'grade': 'A'}


# Important:
# The original and copied dictionaries are separate
# dictionary objects.
#
# copy() is a shallow copy.


# ============================================================
# 39. BUILT-IN FUNCTIONS USED WITH DICTIONARIES
# ============================================================

# Important:
# When built-in functions such as len(), max(), min()
# and sorted() are used directly on a dictionary,
# they operate on its keys by default.
#
# To operate on values, use dictionary.values().


student = {
    "name": "Smith",
    "age": 20,
    "grade": "A"
}



# ---------------------------
# len()
# ---------------------------

# Returns the number of key-value pairs.

print(len(student))
# Output:
# 3


# ---------------------------
# max()
# ---------------------------

# Returns the largest key according to comparison rules.

print(max(student))
# Output:
# name


# ---------------------------
# min()
# ---------------------------

# Returns the smallest key according to comparison rules.

print(min(student))
# Output:
# age


# ---------------------------
# sorted()
# ---------------------------

# Returns a list containing sorted dictionary keys.

print(sorted(student))
# Output:
# ['age', 'grade', 'name']


# Important:
# sorted() returns a list, not a dictionary.


# ============================================================
# 40. DICTIONARY OPERATORS
# ============================================================


student = {
    "name": "Smith",
    "age": 20,
    "grade": "A"
}


# ---------------------------
# Membership: in
# ---------------------------

# Checks whether a key exists in the dictionary.

print("name" in student)
# Output:
# True


print("Smith" in student)
# Output:
# False


# Important:
# Membership testing directly on a dictionary
# checks keys, not values.


# To check dictionary values:

print("Smith" in student.values())
# Output:
# True


# ---------------------------
# Membership: not in
# ---------------------------

print("city" not in student)
# Output:
# True


# ---------------------------
# Equality (==)
# ---------------------------

# Checks whether dictionaries contain the same key-value pairs.
# Their insertion order does not affect equality.


student1 = {
    "name": "Smith",
    "age": 20
}

student2 = {
    "age": 20,
    "name": "Smith"
}

print(student1 == student2)
# Output:
# True


# ---------------------------
# Not Equal (!=)
# ---------------------------

student1 = {
    "name": "Smith",
    "age": 20
}

student2 = {
    "name": "Smith",
    "age": 21
}

print(student1 != student2)
# Output:
# True






