# dò luồng thực thi: 
    # chạy lần 1: lưu giá tiền của nv 1
    # chạy lần 2: reset biến total_budget = 0 và lưu tiền của nv 2 vào
    # chạy lần 3: reset biến total_budget = 0 và lưu tiền của nv 3 vào
    # in ra chỉ có số tiền cần chuẩn bị cho nv 3
# nguyên nhân lỗi: mỗi lần vòng lặp chạy thì biến total_budget sẽ reset về 0
# nên sẽ không lưu số tiền của các nhân viên trước mà chỉ lưu số tiền của nv 3
# lỗi kinh điển: lỗi ở đây là đặt sai vị trí biến tích lũy 

print (" -- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Khởi tạo chiếc hộp dựng tổng tiền ra ngoài vòng lặp
total_budget = 0

# Vòng lặp chạy 3 lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):
    print ("Đang xử lý nhân viên số", employee_number)
    # Nhập mức Lương
    salary = int(input(" Nhập mức Lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print ("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")