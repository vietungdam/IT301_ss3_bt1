# Phân tích và Thiết kế — Hệ thống Bảng Doanh Số Nhân Viên TGDĐ

## 1. Phân tích Input / Output và Edge Cases

Cấu trúc dữ liệu: `staff_list` là một `list` các phần tử dạng `[staff_id, full_name, sales]`.

### Chức năng 1: Xem bảng doanh số
- **Input:** `staff_list`, lựa chọn menu phụ (`1`: thứ tự gốc, `2`: xếp hạng giảm dần).
- **Output (thường):** In danh sách đánh số từ 1 theo định dạng `<stt>. <mã> | <họ tên> | <doanh số> triệu`.
- **Edge cases:**
  - *Bẫy 1 (Doanh số bằng nhau):* Giữ nguyên thứ tự xuất hiện trong bảng gốc (`NV02` đứng trước `NV04`).
  - *Bẫy 3 (Bảng rỗng):* In `Chưa có nhân viên nào.`.
  - *Bẫy 4 (Menu phụ sai):* In `Lựa chọn không hợp lệ.`.

### Chức năng 2: Cập nhật nhân viên
- **Input:** `staff_list`, lựa chọn menu phụ (`1`: cộng doanh số, `2`: xóa nhân viên), `staff_id`, và `amount` (nếu chọn 1).
- **Output (thường):** Cập nhật trực tiếp doanh số hoặc xóa nhân viên khỏi `staff_list`, in thông báo thành công.
- **Edge cases:**
  - *Bẫy 2 (Mã không tồn tại):* In `Lỗi: Không có nhân viên <MÃ>`, bảng giữ nguyên.
  - *Bẫy 2 (Doanh số sai):* Nhập chữ, số âm hoặc 0 -> in thông báo lỗi theo quy định, bảng giữ nguyên.
  - *Bẫy 4 (Menu phụ sai):* In `Lựa chọn không hợp lệ.`.

### Chức năng 3: Cao nhất và thấp nhất
- **Input:** `staff_list`.
- **Output (thường):**
  - `Cao nhất: <mã> | <họ tên> | <doanh số> triệu`
  - `Thấp nhất: <mã> | <họ tên> | <doanh số> triệu`
- **Edge cases:**
  - *Bẫy 1 (Bằng nhau):* Lấy người đứng trước trong bảng (dùng so sánh nghiêm ngặt `>` và `<`).
  - *Bẫy 3 (Bảng rỗng):* In `Chưa có nhân viên nào.`.

### Chức năng 4: Thống kê
- **Input:** `staff_list`, lựa chọn menu phụ (`1`: đếm đạt KPI, `2`: doanh số trung bình), `kpi_threshold` (nếu chọn 1).
- **Output (thường):**
  - Chọn 1: `Đạt KPI <ngưỡng> triệu: <số đạt>/<tổng số> nhân viên.`
  - Chọn 2: Doanh số trung bình làm tròn 1 chữ số thập phân, dùng dấu phẩy (VD: `104,0 triệu`).
- **Edge cases:**
  - *Bẫy 2 (Ngưỡng KPI sai):* Không phải số nguyên dương -> báo lỗi, không tính.
  - *Bẫy 3 (Bảng rỗng):* In `Chưa có nhân viên nào.`, tránh lỗi chia cho 0 (`ZeroDivisionError`).
  - *Bẫy 4 (Menu phụ sai):* In `Lựa chọn không hợp lệ.`.

### Chức năng 5: Thoát & Menu chính sai
- Chọn `5`: In `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc vòng lặp.
- Chọn khác `1-5`: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

### Luồng chương trình (Mã giả)
1. Khởi tạo `staff_list = make_staff()`.
2. Lặp vô hạn:
   - Hiển thị menu chính (1-5) và đọc `choice`.
   - Rẽ nhánh theo `choice`:
     - `1`: Kiểm tra bảng rỗng -> hỏi cách xem -> gọi hàm xem/xếp hạng -> in kết quả.
     - `2`: Hỏi thao tác (cộng/xóa) -> kiểm tra dữ liệu đầu vào -> gọi hàm cập nhật.
     - `3`: Kiểm tra bảng rỗng -> gọi `best_and_worst()` -> in kết quả.
     - `4`: Kiểm tra bảng rỗng -> hỏi loại thống kê -> kiểm tra KPI (nếu có) -> in kết quả.
     - `5`: In lời chào tạm biệt -> thoát vòng lặp.
     - Khác: In thông báo lỗi menu chính.

---

## 2. So sánh `sort()` và `sorted()` khi xếp hạng

| Tiêu chí | `list.sort()` | `sorted(list)` |
|---|---|---|
| **Thứ tự bảng gốc** | Thay đổi trực tiếp (in-place), làm mất thứ tự chấm công gốc. | Giữ nguyên bảng gốc, trả về một danh sách mới đã sắp xếp. |
| **Bộ nhớ phụ** | $O(n)$ (Timsort dùng mảng phụ nội bộ), không tạo list kết quả mới. | $O(n)$ để tạo danh sách kết quả mới + bộ nhớ nội bộ của Timsort. |
| **Tính ổn định (Stable)** | Có (Timsort giữ nguyên thứ tự gốc khi khóa bằng nhau). | Có (Timsort giữ nguyên thứ tự gốc khi khóa bằng nhau). |

- **Lựa chọn:** Dùng `sorted(staff_list, key=lambda item: item[2], reverse=True)`.
- **Lý do:** Đề bài yêu cầu *không được làm thay đổi thứ tự bảng gốc* (dùng để chấm công). Đồng thời, `sorted()` trong Python sử dụng thuật toán **Timsort** có tính ổn định (*stable sort*), nên khi hai nhân viên có doanh số bằng nhau (`NV02` và `NV04`), thứ tự gốc của họ vẫn được giữ nguyên.

---

## 3. Phân tích độ phức tạp: Tìm Cao nhất & Thấp nhất trong một lượt

- **Cách 1: Duyệt một vòng lặp (`best_and_worst`)**
  - **Độ phức tạp thời gian:** $O(n)$ — chỉ duyệt qua danh sách đúng 1 lần, mỗi phần tử thực hiện tối đa 2 phép so sánh.
  - **Độ phức tạp không gian (bộ nhớ phụ):** $O(1)$ — chỉ dùng 2 biến con trỏ `best_staff` và `worst_staff`.
- **Cách 2: Sắp xếp rồi lấy phần tử đầu và cuối**
  - **Độ phức tạp thời gian:** $O(n \log n)$ — do chi phí sắp xếp (Timsort).
  - **Độ phức tạp không gian (bộ nhớ phụ):** $O(n)$ — cần tạo bản sao danh sách để không làm hỏng bảng gốc.
- **Kết luận:** Với quy mô hàng trăm nghìn nhân viên, cách duyệt một lượt ($O(n)$, $O(1)$) nhanh hơn đáng kể và tiết kiệm bộ nhớ hơn nhiều so với cách sắp xếp ($O(n \log n)$, $O(n)$).