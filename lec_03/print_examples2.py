
# strings will by default align to the left
# numbers will by default align to the right
header = "{:=^40}"    # string is 40 chars, ^ means center, = is the space filler
row = "| {:>10} | {:<10} | {:10} |"   # > means right, < means left alignment
rule = "=" * 40

print(header.format(" Sales "))
print(row.format("Oranges", 12, 2.50))
print(row.format("Apples", 8, 1.80))
print(row.format("Durians", 6, 10.50))
print(rule)