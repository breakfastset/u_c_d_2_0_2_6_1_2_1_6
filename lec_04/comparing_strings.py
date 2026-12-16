a = "act"
b = "able"
c = "actor"

# A - Z   -> 65, .... 90
# a - z   -> 97, 98 ... 112             'c' has val of 99, 'b' is 98
print(a > b)    # True, 2nd char comparison  'c' > 'b' -> True
print(a > c)    # False, because string 'actor' is longer