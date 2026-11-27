item = "Sổ tay"
price = 350000000000000000000000.0
quantity = 2
discount_rate = 0.10
subtotal = price * quantity
total = subtotal * (1 - discount_rate)
print(f"{item}: {quantity} x {price:,.0f} = {subtotal:,.0f} đồng")
print(f"Sau giảm giá: {total:,.2f} đồng")