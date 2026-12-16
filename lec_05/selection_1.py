# 1. if only

purchase_amount = 500
if purchase_amount > 799:
    print("Purchase Amount > 799, applying 10% discount")
    purchase_amount = purchase_amount * 0.9

print(f"You need to pay ${purchase_amount:.2f}")