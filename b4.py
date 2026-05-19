print("--- Dữ LIỆU---")

code = input("Mã bệnh nhân:")
body_temperature = float(input("Nhiệt độ cơ thể :"))
heart_rate = int (input("Nhịp tim:"))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bênh nhân:{code}")
print(f"Nhiệt độ cơ thể :{body_temperature } độ C - type{type(body_temperature)}")

print(f"Nhịp tim:{heart_rate} nhịp/phút - type{type(heart_rate)}")

print("DỮ LIỆU HỢP LỆ .MÀN HÌNH MONITOR ĐÃ SẴN SÀNG KẾT NỐI!")
