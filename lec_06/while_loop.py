# 1. prime the loop
# 2. while <condition is True>:
#       3. body of statements
#          ...
#          ...
#       4. update var (to eventually make condition False)
#
# Outside Loop
#
# 1 - 2(True) - 3 - 4 - 2(True) - 3 - 4 - 2(False) - Outside Loop

# Example add up total of all +ve numbers (unknown)
total = 0
num = int(input("Number? "))   # 1. Prime the loop
while num >= 0:    # 2. while <condition>
    total += num   # 3. body
    num = int(input("Another Number? "))  # 4. Update var

# Outside Loop
print("Total of all +ve numbers: ", total)