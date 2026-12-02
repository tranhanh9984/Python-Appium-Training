#In hóa đơn gồm giá gốc, giảm giá, thuế và tổng cuối.
originalPrice = 1000000
discountAmount = 100000
taxPercent = 8
taxAmount = originalPrice * taxPercent / 100
priceAfterDiscount = originalPrice - discountAmount + taxAmount
print ("---HOÁ ĐƠN---")
print (f"Giá gốc: {originalPrice:.0f}")
print (f"Giảm giá: {discountAmount:.0f}")
print (f"Thuế: {taxPercent:.0f}%")
print (f"Tổng tiền: {priceAfterDiscount:.0f} VNĐ")
