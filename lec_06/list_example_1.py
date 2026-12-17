animals = ["okapi", "narwhal", "llama", "orca", "fox", "hornbill", "otter"]
#            0        1           2        3       4       5         6
#           -7      -6           -5        -4     -3      -2         -1

print("animals[0] first: ", animals[0])  # okapi
print("animals[-1] last: ", animals[-1])  # otter
# print("animals[7] ERROR: ", animals[7])   # IndexError

# list slicing     listname[start:end:step]
print("index 2 to the end of list: ", animals[2:])
print("first item to index 2: ", animals[:3])  # end is excluded
print("narwhal, orca only in the list: ", animals[1:5:2]) # start=1, end=5, step=2
print("list in reverse: ", animals[::-1])
# list slicing produces a copy of the original list, DOES NOT affect original animals