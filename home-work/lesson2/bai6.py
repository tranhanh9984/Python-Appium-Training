# Nhập chữ vào ô số và mô tả lỗi.
try: 
    age = int(input("Tuổi của Đậu Đỗ: "))
    print (f"Sang năm Đậu Đỗ sẽ là: {age + 1} tuổi")
except ValueError: 
    print ("Lỗi: Bạn phải nhập số nguyên, không phải chuỗi")

