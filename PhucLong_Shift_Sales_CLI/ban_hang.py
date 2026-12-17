"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000), "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả (tên món, tổng số ly của món trong ca)."""
    # Chuẩn hóa mã để không phân biệt chữ hoa, chữ thường và khoảng trắng.
    code = str(code_text).strip().upper()

    # Kiểm tra mã món trực tiếp bằng dict, không duyệt thực đơn.
    if code not in menu:
        raise ValueError(f"Không có món {code}")

    # Chỉ chấp nhận số nguyên trong khoảng từ 1 đến 20.
    try:
        qty = int(str(qty_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số ly phải từ 1 đến 20")

    if qty < 1 or qty > 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    # Cập nhật số ly bằng thao tác tra cứu và ghi dict O(1) trung bình.
    name, price = menu[code]
    sales[code] = sales.get(code, 0) + qty
    return name, sales[code]


def shift_report(menu, sales):
    """Các dòng thống kê theo thứ tự thực đơn và dòng tổng doanh thu."""
    report = []
    total_revenue = 0

    # Duyệt thực đơn chỉ khi lập báo cáo cuối ca.
    for code, (name, price) in menu.items():
        qty = sales.get(code, 0)
        if qty > 0:
            revenue = qty * price
            total_revenue += revenue
            report.append(f"{name}: {qty} ly, {money(revenue)}đ")

    report.append(f"Tổng doanh thu: {money(total_revenue)}đ")
    return report


def best_sellers(menu, sales):
    """Trả về (tên các món bán nhiều nhất, số ly); giữ thứ tự thực đơn khi hòa."""
    if not sales:
        raise ValueError("Ca này chưa bán món nào")

    # Tìm số ly lớn nhất trong các giá trị đã lưu.
    max_qty = max(sales.values())

    # Lọc theo thứ tự thực đơn để kết quả hòa có thứ tự ổn định.
    names = [
        name
        for code, (name, price) in menu.items()
        if sales.get(code, 0) == max_qty
    ]
    return names, max_qty
