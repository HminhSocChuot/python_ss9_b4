order_list = ["GE001 - PENDING","GE002 - DELIVERING","GE003 - CANCELLED"]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn (1-4):")

    match choice:
        case '1':
            print("Danh sách đơn hàng hiện tại:")
            if order_list:
                for idx,item in enumerate(order_list,start=1):
                    print(f"{idx}. {item}")
            else:
                print("Danh sách đơn hàng hiện đang trống.")
        case '2':
            while True:
                print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                choose = input("Nhập lựa chọn:")
                match choose:
                    case '1':
                        id = input("Nhập mã đơn hàng:").strip().upper()
                        status = input("Nhập trạng thái đơn hàng:").strip().upper()
                        new_order = f"{id} - {status}"
                        order_list.append(new_order)
                    case '2':
                        idx_input = int(input("Nhập vị trí đơn hàng cần sửa:"))
                    
                        idx_ord = idx_input - 1

                        if 0 <= idx_ord < len(order_list):
                            print("Đơn hàng hợp lệ, hiện tại là:",order_list[idx_ord])

                            new_id = input("Nhập mã đơn hàng mới:").strip().upper()
                            new_status = input("Nhập trạng thái đơn hàng mới:").strip().upper()

                            upd_ord = f"{new_id} - {new_status}"
                            order_list[idx_ord] = upd_ord
                        else:
                            print(f"Vị trí không hợp lệ! Vui lòng nhập trong khoảng từ 1 đến {len(order_list)}.")
                    case '3':
                        idx_input = int(input("Nhập vị trí đơn hàng cần sửa:"))
                    
                        idx_ord = idx_input - 1
                        if 0 <= idx_ord < len(order_list):
                            delete_ord = order_list.pop(idx_ord)
        
                            print(f"Đã xóa thành công đơn hàng: {delete_ord}")
                            print(f"Danh sách còn lại: {order_list}")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này")   
                    case '4':
                        break
                    case _:
                        print("Lựa chọn không hợp lệ,nhập lại")
        case '3':
            list_status = []
            for order in order_list:
                part = order.split(" - ")
                status = part[1]
                list_status.append(status)
            print(f"""===== THỐNG KÊ ĐƠN HÀNG =====
- PENDING: {list_status.count('PENDING')} đơn
- DELIVERING: {list_status.count('DELIVERING')} đơn
- COMPLETED: {list_status.count('COMPLETED')} đơn
- CANCELLED: {list_status.count('CANCELLED')} đơn
- Tổng số đơn hàng:{len(order_list)}""")

        case '4':
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
        

# 1. Phân tích Input/Output
# Dữ liệu đầu vào (Input)
#   order_list
#   Dữ liệu từ người dùng (Nhập qua bàn phím):
#   choice (Menu chính) & choose (Menu con)
#   id / new_id
#   status / new_status
#   idx_input
# Dữ liệu đầu ra (Output)
#   Giao diện dòng lệnh
#   Danh sách hiển thị
#   Báo cáo thống kê
#   Thông báo phản hồi

# 2. Đề xuất giải pháp
# Các phương thức và cấu trúc dữ liệu sử dụng
# Vòng lặp lồng nhau (while True)
# Cấu trúc match-case
# Xử lý chuỗi (.strip(), .upper(), .split(" - "))
# Phương thức của mảng

# Luồng hoạt động:
# Bắt đầu
# Khởi tạo danh sách order_list
# Lặp vô hạn:
#     Hiển thị menu chính
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Nếu danh sách không rỗng:
#             Hiển thị các đơn hàng
#         Ngược lại:
#             Thông báo danh sách trống

#     Nếu chọn 2:
#         Hiển thị menu cập nhật
#         Nhập lựa chọn cập nhật

#         Nếu chọn thêm:
#             Nhập mã đơn và trạng thái
#             Thêm vào danh sách

#         Nếu chọn sửa:
#             Nhập vị trí cần sửa
#             Kiểm tra hợp lệ
#             Cập nhật đơn hàng mới

#         Nếu chọn xóa:
#             Nhập vị trí cần xóa
#             Kiểm tra hợp lệ
#             Xóa đơn hàng

#         Nếu chọn quay lại:
#             Quay về menu chính

#     Nếu chọn 3:
#         Đếm số lượng đơn theo từng trạng thái
#         Hiển thị kết quả thống kê

#     Nếu chọn 4:
#         Thoát chương trình

#     Ngược lại:
#         Thông báo lựa chọn không hợp lệ

# Kết thúc