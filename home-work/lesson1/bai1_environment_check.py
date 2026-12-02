# check phiên bản python
import sys
import os 
print ("Python version:", sys.version)

# Thư mục hiện tại
print ("Thư mục hiện tại:", os.getcwd())

# Đường dẫn file đang chạy
print ("Đường dẫn file đang chạy:", os.path.abspath(__file__))



