# Nhập hai số; in tổng, hiệu, tích và thương.
print("1. Nhập hai số để tính toán.")
input1 = float(input("Nhập số thứ nhất: "))
input2 = float(input("Nhập số thứ hai: "))

print(f"Tổng: {input1 + input2}")
print(f"Hiệu: {input1 - input2}")
print(f"Tích: {input1 * input2}")
print(f"Thương: {input1 / input2}")

# Nhập tên, năm sinh và tính tuổi gần đúng.
print("2. Chào bạn! Hãy nhập thông tin của bạn.")
name = input("Tên của bạn: ").strip()
birth_year = int(input("Năm sinh: "))
current_year = int(input("Năm hiện tại: "))
age = current_year - birth_year
print(f"Xin chào {name}! Bạn sinh năm {birth_year} và hiện tại {age} tuổi.")

# Tính tổng đơn hàng sau giảm giá.
print("3. Tính tổng đơn hàng sau giảm giá.")
name = input ("Tên mặt hàng: ")
quantity = float(input("Số lượng đơn hàng: "))
price = float(input("Giá đơn hàng: "))
discount_rate = float(input("Tỷ lệ giảm giá (ví dụ 0.1 cho 10%): "))
subtotal = price * quantity
discount = subtotal * discount_rate
total = subtotal - discount
print(f"Tên mặt hàng: {name}")
print(f"Số lượng: {quantity}")
print(f"Giá: {price}:,.2f}")
print(f"Giảm giá: {discount}:,.2f}")
print(f"Tổng cộng: {total}:,.2f}")

# Chuẩn hóa họ tên có khoảng trắng thừa.
print("4. Chuẩn hóa họ tên.")
name = input("Nhập họ tên: ")
normalized_name = " ".join(name.split())
print(f"Họ tên chuẩn hóa - đã loại bỏ space đầu cuối, và nhiều khoảng trắng: {normalized_name}")

# Đổi độ C sang độ F.
print("5. Đổi độ C sang độ F.")
celsius = float(input("Nhập nhiệt độ (độ C): "))
fahrenheit = (celsius * 9/5) + 32
print(f"Nhiệt độ {celsius}°C tương đương với {fahrenheit}°F.")  

# Nhập chữ vào ô số và mô tả lỗi.
print("6. Nhập chữ vào ô số và mô tả lỗi.")
try:
    input_value = int(input("Nhập một chữ vào ô số: "))
except ValueError:
    print("Lỗi: Bạn đã nhập một giá trị không hợp lệ. Vui lòng nhập một số nguyên.")    



# Tính tiền tip và chia hóa đơn cho số người.
print("7. Tính tiền tip và chia hóa đơn cho số người.")
bill_amount = float(input("Nhập tổng hóa đơn: "))
tip_percentage = float(input("Nhập tỷ lệ tip (ví dụ 0.15 cho 15%): "))
tip_amount = bill_amount * tip_percentage
print(f"Số tiền tip: {tip_amount}")
devide_by_people = int(input("Nhập số người chia hóa đơn: "))
if devide_by_people > 0:
    amount_per_person = (bill_amount + tip_amount) / devide_by_people
    print(f"Mỗi người trả: {amount_per_person}")    


# Đổi số phút thành giờ/phút; kiểm tra các giá trị 0, 59, 60 và 125.
print("8. Đổi số phút thành giờ/phút - kiểm tra các giá trị 0, 59, 60 và 125.")
total_minutes = int(input("Nhập tổng số phút: "))   
hours = total_minutes // 60
print(f"Số giờ: {hours}")


# Tính BMI và định dạng hai chữ số thập phân.
print("9. Tính BMI và định dạng hai chữ số thập phân.")
weight = float(input("Nhập cân nặng (kg): "))
height = float(input("Nhập chiều cao (m): "))
bmi = weight / (height ** 2)
print(f"Chỉ số BMI: {bmi:.2f}")  

# In hóa đơn gồm giá gốc, giảm giá, thuế và tổng cuối.
print("10. In hóa đơn gồm giá gốc, giảm giá, thuế và tổng cuối.")
item_name = input("Tên mặt hàng: ")
item_price = float(input("Giá mặt hàng: "))
item_quantity = int(input("Số lượng: "))
subtotal = item_price * item_quantity
discount = float(input("Giảm giá: "))
tax = float(input("Thuế: "))
total = subtotal - discount + tax
print("\n" + "=" * 40)
print(f"{'BIÊN LAI':^40}")
print("=" * 40)
print(f"{'Mặt hàng':<20}{item_name}")
print(f"{'Giá':<20}{item_price:>20,.2f}")
print(f"{'Số lượng':<20}{item_quantity:>20}")
print("-" * 40)
print(f"{'Thành tiền':<20}{subtotal:>20,.2f}")
print(f"{'Giảm giá':<20}{discount:>20,.2f}")
print(f"{'Thuế':<20}{tax:>20,.2f}")
print("-" * 40)
print(f"{'Tổng cộng':<20}{total:>20,.2f}")
print("=" * 40)

# Chuẩn hóa email bằng strip() và lower().
print("11. Chuẩn hóa email bằng strip() và lower().")
email = input("Nhập email: ")
normalized_email = email.strip().lower()
print(f"Email chuẩn hóa: {normalized_email}")

# Đổi giây thành giờ, phút, giây bằng phép chia nguyên và modulo.
print("12. Đổi giây thành giờ, phút, giây bằng phép chia nguyên và modulo.")
total_seconds = int(input("Nhập tổng số giây: "))
hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60
print(f"Giờ: {hours}, Phút: {minutes}, Giây: {seconds}")

# Tính lương theo giờ, có mức riêng cho giờ làm thêm.
print("13. Tính lương theo giờ, có mức riêng cho giờ làm thêm.")
hourly_rate = float(input("Nhập mức lương theo giờ: "))
overtime_rate = float(input("Nhập mức lương cho giờ làm thêm: "))
hours_worked = float(input("Nhập số giờ làm việc: "))
if hours_worked <= 40:
    total_pay = hourly_rate * hours_worked
else:
    overtime_hours = hours_worked - 40
    total_pay = (hourly_rate * 40) + (overtime_rate * overtime_hours)
print(f"Tổng lương: {total_pay}:,.2f")

# Thử input rỗng, số âm và chữ ở trường số; ghi lại lỗi quan sát được.
# print("14. Thử input rỗng, số âm và chữ ở trường số; ghi lại lỗi quan sát được.")
# input_value = input("Nhập một giá trị rỗng: ")
# if input_value == "":
#     print("Lỗi: Bạn đã nhập một giá trị rỗng. Vui lòng nhập một số.")   
# else:
#     try:
#         number = float(input_value)
#         if number < 0:
#             print("Lỗi: Bạn đã nhập một số âm. Vui lòng nhập một số dương.")
#         else:
#             print(f"Số bạn nhập là: {number}")
#     except ValueError:
#         print("Lỗi: Bạn đã nhập một giá trị không hợp lệ. Vui lòng nhập một số.")
# Thử thách: in biên lai có căn lề và giá tiền hai chữ số thập phân.
print("15. Thử thách: in biên lai có căn lề và giá tiền hai chữ số thập phân.")
item_name = input("Tên mặt hàng: ")
item_price = float(input("Giá mặt hàng: "))
item_quantity = int(input("Số lượng: "))
subtotal = item_price * item_quantity
print("\nBiên lai mua hàng:")
print(f"{'Mặt hàng':<20}{'Giá':>10}{'Số lượng':>10}{'Thành tiền':>15}")
print(f"{item_name:<20}{item_price:>10,.2f}{item_quantity:>10}{subtotal:>15,.2f}")  
