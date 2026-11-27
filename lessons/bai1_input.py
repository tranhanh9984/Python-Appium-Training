# Nhập năm hiện tại, ví dụ 2026
current_year = int(input("Năm hiện tại: "))
name = input("Tên của bạn: ").strip()
birth_year = int(input("Năm sinh: "))
age = current_year - birth_year
print(f"Xin chào {name}, bạn khoảng {age} tuổi.")