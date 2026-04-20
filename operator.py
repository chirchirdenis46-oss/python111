"""
- Arithmetic operators(+,-,*,/,%)
- Boolean Operators(and, or , not)
- Comparison operators(==, =>,<=,!=)
- Assignments operators(=,+=,-=,*=,/=,%=)

"""

#  Arithmetic operators(+,-,*,/,%,**)
numOne = 10
numTwo = 12 
# print(f"{numTwo} + {numOne}  = {numTwo+numOne}") # addition
# print(f"{numTwo} - {numOne}  = {numTwo-numOne}") # subraction
# print(f"{numTwo} x {numOne}  = {numTwo * numOne}") # multiplication
# print(f"{numTwo} / {numOne}  = {numTwo / numOne}") # division
# print(f"{numTwo} % {numOne}  = {numTwo % numOne}") # modulus
# print(f"4 ^ 3  = {4 ** 3}") # power 

# Comparison operators(==, =>,<=,!=)
a = 10
b =11

# print(a > b) #a is greater than b
# print(a<b) # a is less than b
# print(a == b) # equality sign
# print(a >= b) # greater than or equal to sign
# print(a <= b) # less than or equal to sign
# print(a != b ) # not equal to


# - Boolean Operators(and, or , not)
a = 12 
b = 12
c = 11
d = 1

# AND is a strict operator=>both conditons must be true for the situation to be true else false
# print(a == b and c == d)

a = 12 
b = 12
c = 11
d = 1

# OR states that atleast one must be true for the outcome to be true else false
# print(a == b or c == d)

# print(not (a==b and c==d) )

# Assignments operators(=,+=,-=,*=,/=,%=)

a = 10 # assignment 
print(a)
a += 23
print(a)

print("=  and +=")
a = 10 # assignment 
print(a)
a += 23
print(a)

print("=  and %=")
a = 10 # assignment 
print(a)
a %= 23
print(a)

print("=  and -=")
a = 10 # assignment 
print(a)
a -= 23
print(a)

print("=  and *=")
a = 10 # assignment 
print(a)
a *= 23
print(a)

print("=  and /=")
a = 10 # assignment 
print(a)
a /= 23
print(a)

print("=  and **=")
a = 10 # assignment 
print(a)
a **= 23
print(a)

print("=  and //=")
a = 10 # assignment 
print(a)
a //= 23
print(a)