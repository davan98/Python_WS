a = 10
b = "10"
print(type(a)) 
print(type(b))

# Explicit Type Casting
b_new = int(b)
print(type(b_new))
        # a_new = str(a)
        # print(type(a_new))
print(a+b_new)

# Implicit Type Casting 
c = 10
d = 10.5
print(type(c))
print(type(d))
# Python automatically converts the integer to a float before performing the addition 
# c = 10.0 and d = 10.5
print(c+d)