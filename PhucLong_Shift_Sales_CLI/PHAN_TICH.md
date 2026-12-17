# PHÂN TÍCH & THIẾT KẾ
## Phúc Long Shift Sales CLI

## 1. Phân tích Input / Output

| Chức năng | Input | Xử lý | Output |
|---|---|---|---|
| 1. Xem thực đơn | Không có | Duyệt `menu` theo thứ tự khai báo | Mã món, tên món, giá |
| 2. Bán món | Mã món, số ly | Chuẩn hóa mã bằng `strip().upper()`, tra cứu dict, kiểm tra số nguyên 1–20, cộng vào `sales` | Tên món và tổng số ly của món trong ca |
| 3. Thống kê ca | Không có | Duyệt thực đơn, lấy số ly từ `sales`, tính doanh thu từng món và tổng doanh thu | Mỗi món đã bán một dòng theo thứ tự thực đơn; cuối cùng là tổng doanh thu |
| 4. Món bán chạy nhất | Không có | Tìm số ly lớn nhất trong `sales.values()`, lấy tất cả món đạt mức đó theo thứ tự thực đơn | Danh sách món đồng hạng và số ly lớn nhất |
| 5. Thoát | Không có | Kết thúc vòng lặp | `Đã chốt ca. Tạm biệt!` |

### Xử lý các trường hợp biên

- Mã món nhập `td02`, ` TD02 ` hoặc `Td02` đều được chuẩn hóa thành `TD02`.
- Mã không tồn tại: báo `Không có món <MÃ>`; ví dụ `xx99` thành `Không có món XX99`.
- Số ly `0`, `21`, số âm, số thập phân (`2.5`), chữ (`hai`) hoặc rỗng đều báo `Số ly phải từ 1 đến 20`.
- Nếu số ly sai, dict `sales` không bị thay đổi.
- Khi chưa bán món nào, thống kê chỉ in `Tổng doanh thu: 0đ`; chức năng món bán chạy nhất báo `Ca này chưa bán món nào`.
- Nếu nhiều món có cùng số ly lớn nhất, tất cả được liệt kê theo thứ tự trong thực đơn.
- Lựa chọn menu không hợp lệ không làm chương trình dừng; menu được hiển thị lại.

## 2. Luồng chương trình (mã giả)

```text
Tạo menu bằng make_menu()
Tạo sales = {}

Lặp đến khi người dùng chọn 5:
    In menu chính
    Đọc lựa chọn

    Nếu chọn 1:
        In từng món trong menu

    Nếu chọn 2:
        Đọc mã món và số ly
        Gọi sell(menu, sales, mã, số ly)
        Nếu hợp lệ: in tên món và tổng số ly
        Nếu lỗi: in "Lỗi: ..." và tiếp tục vòng lặp

    Nếu chọn 3:
        Gọi shift_report(menu, sales)
        In từng dòng kết quả

    Nếu chọn 4:
        Gọi best_sellers(menu, sales)
        In tất cả món bán chạy nhất
        Nếu ca trống: in thông báo lỗi

    Nếu chọn 5:
        In lời chào và thoát

    Nếu lựa chọn khác:
        In thông báo lựa chọn không hợp lệ
```

## 3. Chạy tay dict `sales` sau các lần bán trong ví dụ

Ban đầu mỗi ca:

```python
sales = {}
```

Lần bán hợp lệ trong ví dụ: mã `td02`, số ly `3`.

1. Chuẩn hóa `td02` thành `TD02`.
2. `TD02` có trong thực đơn.
3. `sales.get("TD02", 0) + 3 = 3`.
4. Ghi `sales["TD02"] = 3`.

Dict sau lần bán:

```python
{"TD02": 3}
```

Lần nhập mã `XX99`, số ly `1` bị từ chối vì mã không có trong thực đơn. Dict không đổi:

```python
{"TD02": 3}
```

Các thao tác nhập số ly sai cũng không cập nhật dict. Chỉ giao dịch hợp lệ mới làm thay đổi số liệu.

## 4. So sánh List cũ và Dict đếm ngay

Gọi `n` là số lần bán trong ca, `m` là số món trong thực đơn.

| Tiêu chí | Cách cũ: lưu từng lần bán trong list | Cách mới: dict đếm ngay |
|---|---|---|
| Khi bán một lần | Thêm một bản ghi vào cuối list: O(1) trung bình | Tra cứu mã và cộng số ly trong dict: O(1) trung bình |
| Bộ nhớ | O(n), lưu toàn bộ n giao dịch | O(m), tối đa một khóa cho mỗi mã món |
| Thống kê cuối ca | Với cách lặp lồng nhau, có thể O(n × m) | Duyệt thực đơn và tra dict: O(m) |
| Chuẩn hóa mã | Phải chuẩn hóa trước khi so sánh; nếu không `td02` và `TD02` bị xem khác nhau | Chuẩn hóa mã trước khi tra dict |
| Phù hợp ca đông | Tốn thời gian vì phải đếm lại giao dịch | Đếm ngay lúc bán, báo cáo nhanh |

Với đề bài có 100.000 lần bán và số món cố định, dict giúp mỗi lần bán chỉ cần tra cứu/cập nhật theo mã, không duyệt lại danh sách giao dịch. Chi phí thống kê cuối ca là O(m), trong đó m là số món trong thực đơn.

**Lưu ý:** `sell()` không duyệt thực đơn hay danh sách bán; các vòng lặp chỉ xuất hiện ở chức năng xem thực đơn, lập báo cáo hoặc lọc món bán chạy.
