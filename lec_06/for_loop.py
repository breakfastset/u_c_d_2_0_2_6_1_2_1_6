# 1. while loops are meant for indeterminate repetitions
# 2. for loops are meant for known number of repetitions

# iterable is a collection of multiple items
# for <x> in <iterable>:
#     <statement>

for char in "hello":   # "hello" is an iterable
    print(char)

print()
for item in ["hi", "bye", "night"]:  # list is an iterable
    print(item)

# for i in 123456789:   # fail because numbers are not iterables
#    print(i)

# range(start, end, step)
#    start is defaulted to 0
#    end is excluded
#    step is defaulted to +1
print()
for i in range(5):   #  range(0, 5, 1)
    print(i)         #  0 1 2 3 4

print()
for i in range(2, 6):  # range(2, 6, 1)
    print(i)         #  2 3 4 5

print()
for i in range(3, 19, 4):  # step = 4
    print(i)    #  3 7 11 15

print()
for i in range(5, 0, -1):
    print(i)   # 5 4 3 2 1


