#Tính BMI, định dạng hai chữ số thập phân.
weight = float(input ("Cân nặng của bạn (kg): "))
height = float(input ("Chiều cao của bạn (m): "))
BMI = weight / (height * height)
print (f" BMI của bạn là: {BMI :.0f}")