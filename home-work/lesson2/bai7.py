# Tính tiền tip và chia hóa đơn cho số người.
tipAmount = float(input("Tiền được tip: "))
numPeople = int(input("Số người được chia hoá đơn: "))
eachPersonReceive = tipAmount / numPeople
print (f"Mỗi người được nhận: {eachPersonReceive:.0f} VNĐ")

