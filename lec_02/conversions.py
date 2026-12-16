a = "3"
b = "3.14"

x = int(a)          # int("3")
print(x, type(x))

y = float(b)        # float("3.14")
print(y, type(y))

z = float(a)        # float("3")
print(z, type(z))

# w = int(b)          # int("3.14") is not ok
# print(w, type(w))

# rectified version
u = int(float(b))    # int(float("3.14")) => int(3.14)
print(u, type(u))

