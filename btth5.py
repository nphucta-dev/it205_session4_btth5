print("=== HỆ THỐNG KIỂM TOÁN DOANH THU RIKKEI STORE ===")

is_run_while = True

total_revenue = 0
total_orders = 0
large_orders = 0

choice = input("Bạn có muốn truy cập vào ứng dụng? (Nhấn 1 để vào): ")

if choice == "1":

    while is_run_while:

        bill_value = int(input(f"Khách hàng {total_orders + 1} - Nhập giá trị hóa đơn: "))

        if bill_value < 0:
            print("Giá trị hóa đơn không hợp lệ!")
            continue

        # Cộng dồn doanh thu
        total_revenue += bill_value

        # Đếm số hóa đơn
        total_orders += 1

        # Đếm hóa đơn lớn
        if bill_value >= 1000000:
            large_orders += 1

        continue_input = input("Có muốn nhập tiếp không? (Nhấn K để dừng): ").lower()

        if continue_input == "k":
            is_run_while = False

    print("\n--- BÁO CÁO TỔNG KẾT ---")
    print(f"Tổng số hóa đơn đã xử lý: {total_orders}")
    print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VND")
    print(f"Số hóa đơn lớn (>= 1.000.000 VND): {large_orders}")

    percent_large_orders = (large_orders / total_orders) * 100
    print(f"Tỷ lệ hóa đơn lớn: {percent_large_orders:.2f}%")

else:
    print("Đã thoát chương trình!")