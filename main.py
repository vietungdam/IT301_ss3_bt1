from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    make_staff,
    rank_staff,
    remove_staff,
)


def parse_positive_int(raw_text):
    # Chuyển chuỗi sang số nguyên dương; trả về None nếu không hợp lệ
    try:
        value = int(raw_text.strip())
        return value if value > 0 else None
    except ValueError:
        return None


def print_staff_table(staff_list):
    # In danh sách nhân viên theo đúng định dạng đề bài
    for index, staff in enumerate(staff_list, start=1):
        print(f"{index}. {staff[0]} | {staff[1]} | {staff[2]} triệu")


def format_decimal_vn(value):
    # Định dạng 1 chữ số thập phân dùng dấu phẩy (VD: 104,0)
    return f"{value:.1f}".replace(".", ",")


def handle_view_board(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()

    match sub_choice:
        case "1":
            print_staff_table(staff_list)
        case "2":
            ranked_list = rank_staff(staff_list)
            print_staff_table(ranked_list)
        case _:
            print("Lựa chọn không hợp lệ.")


def handle_update_staff(staff_list):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    match sub_choice:
        case "1":
            staff_id = input("Nhập mã nhân viên: ").strip()
            raw_amount = input("Nhập doanh số đơn mới (triệu): ")
            amount = parse_positive_int(raw_amount)
            if amount is None:
                print("Lỗi: Doanh số phải là số nguyên dương.")
                return

            success, error_msg = add_sales(staff_list, staff_id, amount)
            if not success:
                print(error_msg)
            else:
                print(f"Đã cộng {amount} triệu cho nhân viên {staff_id}.")

        case "2":
            staff_id = input("Nhập mã nhân viên cần xóa: ").strip()
            success, error_msg = remove_staff(staff_list, staff_id)
            if not success:
                print(error_msg)
            else:
                print(f"Đã xóa nhân viên {staff_id}.")

        case _:
            print("Lựa chọn không hợp lệ.")


def handle_best_and_worst(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    best_staff, worst_staff = best_and_worst(staff_list)
    print(f"Cao nhất: {best_staff[0]} | {best_staff[1]} | {best_staff[2]} triệu")
    print(f"Thấp nhất: {worst_staff[0]} | {worst_staff[1]} | {worst_staff[2]} triệu")


def handle_statistics(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    match sub_choice:
        case "1":
            raw_kpi = input("Ngưỡng KPI (triệu): ")
            kpi_threshold = parse_positive_int(raw_kpi)
            if kpi_threshold is None:
                print("Lỗi: Ngưỡng KPI phải là số nguyên dương.")
                return

            passed_count = count_kpi(staff_list, kpi_threshold)
            print(f"Đạt KPI {kpi_threshold} triệu: {passed_count}/{len(staff_list)} nhân viên.")

        case "2":
            avg_value = average_sales(staff_list)
            print(f"Doanh số trung bình: {format_decimal_vn(avg_value)} triệu")

        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    staff_list = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                handle_view_board(staff_list)
            case "2":
                handle_update_staff(staff_list)
            case "3":
                handle_best_and_worst(staff_list)
            case "4":
                handle_statistics(staff_list)
            case "5":
                print("Đã chốt bảng doanh số. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()