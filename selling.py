selling_cost = float(input("Enter selling cost: "))
actual_cost = float(input("Enter actual cost: "))

if selling_cost > actual_cost:
    profit = selling_cost - actual_cost
    print(f"Profit = Rs. {profit}")
elif actual_cost > selling_cost:
    loss = actual_cost - selling_cost
    print(f"Loss = Rs. {loss}")
else:
    print("No profit, no loss.")