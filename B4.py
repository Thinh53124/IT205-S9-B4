"""
PHÂN TÍCH INPUT / OUTPUT:
1. Input:
- Lựa chọn menu chính và menu con (kiểu str)
- Mã đơn hàng (kiểu str)
- Trạng thái đơn hàng (kiểu str)
- Vị trí cần sửa / xóa (kiểu str -> ép sang int)

2. Output:
- Hiển thị danh sách đơn hàng
- Thông báo thêm / sửa / xóa thành công
- Thông báo lỗi nếu dữ liệu không hợp lệ
- Thống kê số lượng đơn hàng theo trạng thái
- Thông báo thoát chương trình

ĐỀ XUẤT GIẢI PHÁP:
1. Dùng vòng lặp while True cho menu chính
2. Dùng thêm vòng lặp while cho menu cập nhật

3. Chuẩn hóa dữ liệu bằng:
- strip() -> xóa khoảng trắng
- upper() -> chuyển chữ hoa

4. Dùng:
- append() để thêm đơn hàng
- Gán qua index để sửa đơn hàng
- pop(index) để xóa đơn hàng theo vị trí

5. Kiểm tra dữ liệu:
- isdigit() để kiểm tra vị trí nhập có phải số hay không
- Kiểm tra vị trí hợp lệ:
0 <= index < len(order_list)

6. Thống kê trạng thái:
- Duyệt từng phần tử trong list
- split(" - ") để lấy trạng thái
- Đếm số lượng từng trạng thái

THUẬT TOÁN (PSEUDOCODE):
B1: Khởi tạo order_list

B2: Lặp menu chính:
    - Hiển thị menu
    - Nhập lựa chọn

B3:
    Nếu chọn 1:
        - Hiển thị danh sách đơn hàng

    Nếu chọn 2:
        - Hiển thị menu cập nhật

        Nếu chọn 1:
            - Nhập mã + trạng thái
            - Chuẩn hóa dữ liệu
            - append() vào list

        Nếu chọn 2:
            - Nhập vị trí
            - Kiểm tra hợp lệ
            - Nhập dữ liệu mới
            - Cập nhật bằng index

        Nếu chọn 3:
            - Nhập vị trí
            - Kiểm tra hợp lệ
            - pop(index)
            - Hiển thị đơn vừa xóa

        Nếu chọn 4:
            - Quay lại menu chính

    Nếu chọn 3:
        - Thống kê số lượng theo trạng thái

    Nếu chọn 4:
        - Thoát chương trình
        - break

    Ngược lại:
        - Báo lỗi lựa chọn không hợp lệ
"""

# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    # Menu chính
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    main_choice = input("Nhập lựa chọn của bạn: ").strip()

    # Chức năng 1: Hiển thị danh sách
    if main_choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    # Chức năng 2: Cập nhật danh sách
    elif main_choice == "2":

        while True:
            # Menu cập nhật
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            update_choice = input("Nhập lựa chọn của bạn: ").strip()

            # 2.1 Thêm đơn hàng mới
            if update_choice == "1":
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                new_order = f"{order_code} - {order_status}"

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            # 2.2 Sửa đơn hàng theo vị trí
            elif update_choice == "2":
                position = input("Nhập vị trí cần sửa: ").strip()

                # Kiểm tra nhập số
                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)

                # Kiểm tra vị trí hợp lệ
                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                # Chuyển về index
                index = position - 1

                # Nhập dữ liệu mới
                order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                order_status = input("Nhập trạng thái mới: ").strip().upper()

                updated_order = f"{order_code} - {order_status}"

                # Cập nhật đơn hàng
                order_list[index] = updated_order

                print("Cập nhật đơn hàng thành công!")

            # 2.3 Xóa đơn hàng theo vị trí
            elif update_choice == "3":
                position = input("Nhập vị trí cần xóa: ").strip()

                # Kiểm tra nhập số
                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)

                # Kiểm tra vị trí hợp lệ
                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                # Xóa đơn hàng
                removed_order = order_list.pop(position - 1)

                print(f"Đã xóa đơn hàng: {removed_order}")

            # 2.4 Quay lại menu chính
            elif update_choice == "4":
                break

            # Sai lựa chọn menu con
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    # Chức năng 3: Thống kê đơn hàng
    elif main_choice == "3":

        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        # Duyệt danh sách đơn hàng
        for order in order_list:
            order_parts = order.split(" - ")

            # Lấy trạng thái
            status = order_parts[1]

            # Đếm số lượng
            if status == "PENDING":
                pending_count += 1

            elif status == "DELIVERING":
                delivering_count += 1

            elif status == "COMPLETED":
                completed_count += 1

            elif status == "CANCELLED":
                cancelled_count += 1

        # Hiển thị thống kê
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending_count}")
        print(f"DELIVERING: {delivering_count}")
        print(f"COMPLETED: {completed_count}")
        print(f"CANCELLED: {cancelled_count}")
        print(f"Tổng số đơn hàng: {len(order_list)}")

    # Chức năng 4: Thoát
    elif main_choice == "4":
        print("Thoát chương trình")
        break

    # Sai menu chính
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")