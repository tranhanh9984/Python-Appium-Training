# hỏi tên, năm hiện tại và năm sinh; in lời chào kèm tuổi ước tính.
print("Chào bạn! Hãy nhập thông tin của bạn.")
current_year = int(input("Năm hiện tại: "))
name = input("Tên của bạn: ").strip()
birth_year = int(input("Năm sinh: "))

age = current_year - birth_year
print(f"Xin chào {name}! Bạn sinh năm {birth_year} và hiện tại {age} tuổi.")