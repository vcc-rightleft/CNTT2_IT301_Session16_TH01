"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def _read_number(text, lower, upper, message):
    """Kiểm tra giá và k trước khi chuyển sang số nguyên."""
    digits = text.strip().lstrip("0")
    # Cả giá và k đều dương. Chặn chuỗi quá dài trước khi gọi int.
    if not digits.isdecimal() or len(digits) > len(str(upper)):
        raise ValueError(message)
    value = int(digits)
    if not lower <= value <= upper:
        raise ValueError(message)
    return value


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    return _read_number(text, 1000, 500000, "Giá phải là số nguyên từ 1000 đến 500000")


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().casefold()
    for index, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == target:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, name) != -1:
        raise ValueError(f"Mặt hàng đã có: {name}")
    price = check_price(price_text)
    items.append([name, price])
    return name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    name = name.strip()
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    index = find_index(items, name)
    if index == -1:
        raise ValueError(f"Không có mặt hàng {name}")

    # Chỉ ghi vào bảng khi đã kiểm tra xong giá mới.
    new_price = check_price(price_text)
    item_name, old_price = items[index]
    items[index][1] = new_price
    return item_name, old_price, new_price


def _select_rows(items, count):
    """Chọn count dòng đầu bằng Selection sort trên các cặp độc lập."""
    rows = [item.copy() for item in items]
    # So giá trước, chỉ xét tên khi hai giá bằng nhau.
    keys = [(price, name.strip().casefold()) for name, price in rows]
    n = len(rows)
    for i in range(min(count, n - 1)):
        min_index = i
        for j in range(i + 1, n):
            if keys[j] < keys[min_index]:
                min_index = j
        if min_index != i:
            rows[i], rows[min_index] = rows[min_index], rows[i]
            keys[i], keys[min_index] = keys[min_index], keys[i]
    return rows[:count]


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    return _select_rows(items, len(items))


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    n = len(items)
    k = _read_number(k_text, 1, n, f"Số mặt hàng phải từ 1 đến {n}")
    return _select_rows(items, k)
