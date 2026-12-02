Loại lỗi: ValueError
Xảy ra ở: File "/Users/DuongNTT2/Python-Appium-Training/home-work/lesson2/bai6.py", line 2, in <module>
    age = int(input("Tuổi của Đậu Đỗ: "))
Vì sao: input trả về chuỗi là string, int () không đổi chuỗi string thành số nguyên được.
Chương trình;: Dừng ngay, không chạy dòng print phía sau