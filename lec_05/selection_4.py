# 4. nested ifs - testing 2 or more different conditions

age = int(input("Age? "))
working_status = input("Working (Y/N)?")
is_working = (working_status == "Y")

payout = 0
if age >= 65 and is_working:
    payout = 500
elif age >= 65 and not is_working:
    payout = 800
elif age >= 40 and is_working:
    payout = 100
elif age >= 40 and not is_working:
    payout = 600

print(f"You will get ${payout}")
print("--" * 20)

if age >= 65:
    if is_working:
        payout = 500
    else:
        payout = 800
elif age >= 40:
    if is_working:
        payout = 100
    else:
        payout = 600
print(f"You will get ${payout}")
