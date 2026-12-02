# Tính tổng đơn hàng sau giảm giá
total = float (input ("Tổng tiền hàng chưa giảm giá: "))
discount = float (input ("Phần trăm giảm giá: "))
discount_amount = total * discount / 100
final_total = total - discount_amount 
print (f"Tổng đơn hàng sau giảm giá: {final_total:.0f}")
