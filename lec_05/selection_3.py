# 3. if .. elif .. elif .. else

score = 80
if 80 <= score <= 100:
    grade = "A"
elif 60 <= score < 80:
    grade = "B"
elif 40 <= score < 60:
    grade = "C"
elif 0 <= score < 40:
    grade = "F"
else:
    grade = "Undefined"

print(f"You got {grade} for score of {score}")