scores = [56, 78, 90, 45, 32, 67, 88, 50, 64]

total = sum(scores)
average = total / len(scores)
highest = max(scores)
lowest = min(scores)

print(f"Average of {len(scores)} scores: {average:.1f}")
print(f"Range = {lowest:.1f} - {highest:.1f}")