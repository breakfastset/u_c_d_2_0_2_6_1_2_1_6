# a matrix is a list of lists.

seatings = [
    ["Tim", "Siti", "Lim"],        # 0
    ["Tan", "Nguyen", "Fam"],      # 1
    ["Chen", "Ahmad", "Asri"],     # 2
    ["Fong", "Finn", "Singh"]      # 3
]    #  0       1        2

print("Num rows: ", len(seatings))
print("Num columns: ", len(seatings[0]))
print("1st row 1st col: ", seatings[0][0])   # Tim
print("Last row las col: ", seatings[-1][-1])   # Singh
print("-" * 40)

for row in range(len(seatings)):
    print("|", end="")
    for col in range(len(seatings[row])):
        print(f"{seatings[row][col]:^12}", end="|")
    print()  # print new line for each row
    print("-" * 40)