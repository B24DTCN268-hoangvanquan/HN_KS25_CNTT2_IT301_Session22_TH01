"""Chương trình menu dòng lệnh ghép sách dùng hết phiếu quà tặng Fahasa. Chạy: python main.py"""
from phieu_qua import make_books, money, check_amount, find_pair, find_many, add_book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def format_pair(books, amount, pair):
    """Định dạng một dòng kết quả cho phiếu quà tặng."""
    if pair is None:
        return f"Phiếu {money(amount)}: không có hai cuốn nào vừa đúng"
    i, j = pair
    b1, b2 = books[i], books[j]
    return f"Phiếu {money(amount)}: {b1[0]} {b1[1]} + {b2[0]} {b2[1]}"


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    books = make_books()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for stt, (code, title, price) in enumerate(books, 1):
                print(f"{stt}. {code} | {title} | {money(price)}")
            print(f"Có {len(books)} cuốn")
        elif choice == "2":
            try:
                amount = check_amount(input("Giá trị phiếu: "))
                pair = find_pair(books, amount)
                print(format_pair(books, amount, pair))
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                results = find_many(books, input("Danh sách phiếu: "))
                for amount, pair in results:
                    print(format_pair(books, amount, pair))
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            try:
                code = input("Mã sách: ")
                title = input("Tên sách: ")
                price_text = input("Giá sách: ")
                entry = add_book(books, code, title, price_text)
                print(f"Đã thêm {entry[0]} | {entry[1]} | {money(entry[2])}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            print(f"Kho có {len(books)} cuốn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
