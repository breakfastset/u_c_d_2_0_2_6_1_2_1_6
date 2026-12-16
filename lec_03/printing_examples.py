name = "Kuando"   # str
age = 18          # int
height = 1.83123     # float

# Desired output: I am Kuando, 19 next year and stands at 1.83m.

# sep="" means separator is an empty, replacing the default white space
print("I am ", name, ", " , age + 1, " next year and stands at ", round(height, 2), "m.", sep="")

print("I am " + name + ", " + str(age+ 1) + " next year and stands at " + str(round(height, 2)) + "m.")

# .2f refers to 2 decimal points.  formatting is on the right hand side of :
print("I am {}, {} next year and stands at {:.2f}m.".format(name, age + 1, height))

print(f"I am {name}, {age + 1} next year and stands at {height:.2f}m.")

# print(name + age)
