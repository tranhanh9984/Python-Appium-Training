#Nhập tên, năm sinh và tính tuổi gần đúng
name = input("Tên của bạn: ")
current_year = int(input ("Năm hiện tại: "))
birth_year = int(input ("Năm sinh của bạn: "))
age = current_year - birth_year 
print (f"{name} khoảng {age} tuổi")
