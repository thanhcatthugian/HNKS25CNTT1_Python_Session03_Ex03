for i in range(1,4):
    print(f"Nhân viên {i}")
    staff_id = str(input("Nhập mã nhân viên: "))
    staff_name = str(input("Nhập họ tên nhân viên: "))
    department = str(input("Phòng ban công tác: "))
    if staff_id.strip() == "" or staff_name.strip()=="":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã người dùng không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này")
    else:
        print(f"Hồ sơ nhân viên {i}")
        print(f"Tên: {staff_name}")
        print(f"ID: {staff_id}")
        print(f"Phòng ban công tác: {department}")

'''
Cách giải quyết vấn đề để trống:
    dùng lệnh strip() để bỏ khoảng trống 2 đầu nhập liệu
    so sánh biến với "" để kiểm tra 
    dùng if-else để giải quyết logic xử lý 
'''