units = float(input("Enter total units consumed: "))
if units <= 50:
    bill = units * 0.50
elif units <= 150:
    bill = (50 * 0.50) + ((units - 50) * 0.75)
elif units <= 250:
    bill = (50 * 0.50) + (100 * 0.75) + ((units - 150) * 1.25)
else:
    bill = (50 * 0.50) + (100 * 0.75) + (100 * 1.25) + ((units - 250) * 1.50)
surcharge = bill * 0.17
total_bill = bill + surcharge
print(f"Electricity Bill = Rs. {total_bill:.2f}")