"""Ghép hai cuốn sách dùng hết phiếu quà tặng của Nhà sách Fahasa: bảng băm duyệt một lượt."""


def make_books():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, giá) theo thứ tự nhập kho, CHƯA xếp theo giá."""
    return [("FH101", "Dế Mèn phiêu lưu ký", 65000), ("FH102", "Tuổi thơ dữ dội", 120000), ("FH103", "Số đỏ", 85000),
            ("FH104", "Đất rừng phương Nam", 135000), ("FH105", "Truyện Kiều", 85000), ("FH106", "Nhật ký trong tù", 50000),
            ("FH107", "Vợ nhặt", 45000), ("FH108", "Lão Hạc", 115000)]


def money(value):
    """Có sẵn. 200000 -> "200.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 5000000, cho phép dấu chấm ngăn cách (200.000); trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not (1000 <= int(t) <= 5000000):
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 5000000")
    return int(t)


def find_pair(books, voucher):
    """Tìm hai cuốn khác nhau có tổng giá đúng bằng voucher bằng bảng băm duyệt một lượt.

    Tra trước rồi mới ghi để không ghép một cuốn với chính nó.
    Trả về ((i, j)) với i < j (cuốn đứng trước trong kho trước), hoặc None nếu không có.
    """
    seen = {}
    for idx, (_, _, price) in enumerate(books):
        need = voucher - price
        if need in seen:
            return (seen[need], idx)
        if price not in seen:
            seen[price] = idx
    return None


def find_many(books, raw_text):
    """Tìm cặp sách cho nhiều phiếu nhập cách nhau bằng dấu chấm phẩy (vd: "200000; 90000")."""
    parts = [p.strip() for p in raw_text.split(";") if p.strip()]
    if not parts:
        raise ValueError("Chưa nhập phiếu nào")

    amounts = []
    for k, part in enumerate(parts, 1):
        try:
            amounts.append(check_amount(part))
        except ValueError as err:
            raise ValueError(f"Phiếu thứ {k}: {err}")

    results = []
    for amount in amounts:
        pair = find_pair(books, amount)
        results.append((amount, pair))
    return results


def add_book(books, code, title, price_text):
    """Thêm sách mới vào kho; kiểm tra mã FH + 3 chữ số, không trùng, tên 1-40 ký tự, giá hợp lệ."""
    norm_code = code.strip().upper() if isinstance(code, str) else ""
    if len(norm_code) != 5 or not norm_code.startswith("FH") or not norm_code[2:].isdigit():
        raise ValueError("Mã sách phải có dạng FH và 3 chữ số")

    if any(b[0] == norm_code for b in books):
        raise ValueError(f"Mã sách đã có: {norm_code}")

    clean_title = title.strip() if isinstance(title, str) else ""
    if not (1 <= len(clean_title) <= 40):
        raise ValueError("Tên sách phải có từ 1 đến 40 ký tự")

    price = check_amount(price_text)
    entry = (norm_code, clean_title, price)
    books.append(entry)
    return entry


def add_book(books, codes, code, name, price_text):
    """Thêm sách vào cuối books; codes là tập mã đang có (cập nhật luôn). Trả bộ (mã, tên, giá) đã thêm."""
    raise NotImplementedError
