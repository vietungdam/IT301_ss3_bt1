def make_staff():
    # Dữ liệu mẫu ban đầu của 5 nhân viên
    return [
        ["NV01", "Nguyễn Hải", 120],
        ["NV02", "Trần Mai", 95],
        ["NV03", "Lê Phong", 150],
        ["NV04", "Phạm Quỳnh", 95],
        ["NV05", "Đỗ Khoa", 60],
    ]


def rank_staff(staff_list):
    # Trả về danh sách mới xếp hạng doanh số giảm dần, giữ nguyên bảng gốc
    return sorted(staff_list, key=lambda staff: staff[2], reverse=True)


def find_staff_index(staff_list, staff_id):
    # Tìm vị trí nhân viên theo mã; trả về -1 nếu không tồn tại
    for index, staff in enumerate(staff_list):
        if staff[0] == staff_id:
            return index
    return -1


def add_sales(staff_list, staff_id, amount):
    # Cộng thêm doanh số cho nhân viên; trả về (thành_công, thông_báo_lỗi)
    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        return False, "Lỗi: Doanh số phải là số nguyên dương."

    index = find_staff_index(staff_list, staff_id)
    if index == -1:
        return False, f"Lỗi: Không có nhân viên {staff_id}"

    staff_list[index][2] += amount
    return True, ""


def remove_staff(staff_list, staff_id):
    # Xóa nhân viên theo mã; trả về (thành_công, thông_báo_lỗi)
    index = find_staff_index(staff_list, staff_id)
    if index == -1:
        return False, f"Lỗi: Không có nhân viên {staff_id}"

    staff_list.pop(index)
    return True, ""


def best_and_worst(staff_list):
    # Tìm đồng thời nhân viên cao nhất và thấp nhất trong 1 lượt duyệt O(n), O(1)
    if not staff_list:
        return None, None

    best_staff = staff_list[0]
    worst_staff = staff_list[0]

    for staff in staff_list[1:]:
        # Dùng > và < nghiêm ngặt để khi bằng nhau luôn giữ người đứng trước
        if staff[2] > best_staff[2]:
            best_staff = staff
        if staff[2] < worst_staff[2]:
            worst_staff = staff

    return best_staff, worst_staff


def count_kpi(staff_list, kpi_threshold):
    # Đếm số nhân viên có doanh số >= ngưỡng KPI
    count = 0
    for staff in staff_list:
        if staff[2] >= kpi_threshold:
            count += 1
    return count


def average_sales(staff_list):
    # Tính doanh số trung bình; trả về None nếu danh sách rỗng
    if not staff_list:
        return None

    total_sales = 0
    for staff in staff_list:
        total_sales += staff[2]
    return total_sales / len(staff_list)