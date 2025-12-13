# Type Casting in Python

a = "32.1"
b = float(a) # a but the type should be float
t = type(b)

print(t)



# write code to do type conversion between all datatypes
# Original values
a = 10       # int
b = 3.14     # float
c = "123"    # string
d = "Hello"  # string non-numeric
e = True     # boolean
f = False    # boolean

print("----- INT Conversion -----")
print(int(b))      # float to int → 3
print(int(c))      # numeric string to int → 123
print(int(e))      # True → 1
print(int(f))      # False → 0
# print(int(d))    # non-numeric string → error

print("\n----- FLOAT Conversion -----")
print(float(a))    # int to float → 10.0
print(float(c))    # numeric string to float → 123.0
print(float(e))    # True → 1.0
print(float(f))    # False → 0.0
# print(float(d))  # non-numeric string → error

print("\n----- STRING Conversion -----")
print(str(a))      # int → "10"
print(str(b))      # float → "3.14"
print(str(e))      # True → "True"
print(str(f))      # False → "False"

print("\n----- BOOLEAN Conversion -----")
print(bool(a))     # 10 → True
print(bool(0))     # 0 → False
print(bool(b))     # 3.14 → True
print(bool(0.0))   # 0.0 → False
print(bool(c))     # "123" → True
print(bool(""))    # empty string → False
print(bool(d))     # "Hello" → True
print(bool(f))     # False → False









