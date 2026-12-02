#Đổi số phút thành giờ/phút; kiểm tra các giá trị 0, 59, 60 và 125.

minutes = int(input("Nhập số phút: "))
hours = minutes // 60
minutes = minutes % 60
print (f"{hours} giờ {minutes} phút")