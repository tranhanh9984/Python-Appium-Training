#Chuẩn hóa họ tên có khoảng trắng thừa.

name = input ("Tên của bạn: ")
clean_name = name.strip() .title()
print (f"Tên của bạn là: {clean_name}")

#strip(): bỏ khoảng trắng thừa ở đầu và cuối
#title(): Viết hoa chữ cái đầu tiên ở mỗi từ
#split(): tách chuỗi thành danh sách các từ
#join(): nối danh sách các từ thành chuỗi
