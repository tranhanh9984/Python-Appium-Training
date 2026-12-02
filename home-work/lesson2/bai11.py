#Tính lương theo giờ, có mức riêng cho giờ làm thêm.
salaryPerDay = float(input ("Tiền lương 1 ngày (VNĐ): "))
workingDay = float(input("Số ngày làm việc trong tháng: "))
overtimeWorkingDay =  salaryPerDay * 1.5/100
overtimeWeeklyday = salaryPerDay * 300/100

#Tính lương theo giờ
print (f"Lương theo giờ: {salaryPerDay / 8:.0f} VNĐ")
print (f"Lương làm thêm giờ ngày thường (VNĐ/ngày): {overtimeWorkingDay}")
print (f"Lương làm thêm giờ ngày cuối tuần (VNĐ/ngày): {overtimeWeeklyday}")