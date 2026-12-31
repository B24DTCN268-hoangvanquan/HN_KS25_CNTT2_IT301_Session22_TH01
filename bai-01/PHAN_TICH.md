# Phân tích và thiết kế: ghép sách dùng hết phiếu quà tặng Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sách | Chọn `1` | `<stt>. <mã> | <tên> | <giá>` + `Có <n> cuốn` | Kho rỗng: `Có 0 cuốn` |
| 2. Tìm cho một phiếu | `voucher` (`str`) | `Phiếu <giá trị>: <mã> <tên> + <mã> <tên>` | Không có: `Phiếu <giá trị>: không có hai cuốn nào vừa đúng`; sai tiền: `Lỗi: Số tiền phải là số nguyên từ 1000 đến 5000000` |
| 3. Tìm cho nhiều phiếu | Chuỗi cách nhau bởi `;` | In từng dòng kết quả theo thứ tự nhập | Rỗng: `Lỗi: Chưa nhập phiếu nào`; sai: `Lỗi: Phiếu thứ <k>: <lỗi>` |
| 4. Thêm sách | `code`, `title`, `price_text` | `Đã thêm <mã> | <tên> | <giá>` | Sai mã / trùng / tên / giá theo đúng thông báo đề |
| 5. Thoát | Chọn `5` | `Kho có <n> cuốn. Tạm biệt!` | Sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `books = make_books()`.
2. Vòng lặp menu `1..5`:
   - `1`: duyệt in danh sách sách và tổng số cuốn.
   - `2`: kiểm tra số tiền bằng `check_amount`, gọi `find_pair`, in kết quả.
   - `3`: tách chuỗi theo `;`, kiểm tra toàn bộ phiếu trước khi in kết quả.
   - `4`: kiểm tra mã `FH` + 3 chữ số, kiểm tra trùng, tên 1–40 ký tự, giá hợp lệ rồi thêm vào cuối kho.
   - `5`: in tổng số cuốn và thoát.

## 3. Các bước của `find_pair` và chạy tay (phiếu 200.000đ)

- B1: Khởi tạo `seen = {}`.
- B2: Duyệt `idx, (_, _, price)` từ đầu đến cuối `books`.
- B3: Tính `need = voucher - price`.
- B4: Nếu `need in seen`, trả về `(seen[need], idx)`.
- B5: Nếu `price not in seen`, ghi `seen[price] = idx`.
- B6: Hết danh sách không thấy thì trả về `None`.

| idx | Cuốn đang xét (giá) | Giá cần tìm (`need`) | Có trong `seen`? | `seen` sau bước |
|---|---|---|---|---|
| 0 | FH101 (65.000) | 135.000 | Không | `{65000: 0}` |
| 1 | FH102 (120.000) | 80.000 | Không | `{65000: 0, 120000: 1}` |
| 2 | FH103 (85.000) | 115.000 | Không | `{65000: 0, 120000: 1, 85000: 2}` |
| 3 | FH104 (135.000) | 65.000 | Có (`seen[65000] = 0`) | Trả về `(0, 3)` |

## 4. Vì sao phải tra trước rồi mới ghi?

- Với phiếu `240.000đ` (kho chỉ có một cuốn `FH102` giá `120.000đ`), nếu ghi `seen[120000] = 1` trước rồi mới tra `240000 - 120000 = 120000`, thuật toán sẽ tự khớp chính `FH102` với chính nó (`(1, 1)`), sai nghiệp vụ.
- Khi tra trước rồi mới ghi, hai cuốn cùng giá  vẫn tìm được: cuốn thứ nhất được ghi vào `seen[85000] = 2`, đến cuốn thứ hai mới tra thấy `85000` ở chỉ số `2` và trả về `(2, 4)`.

## 5. Số cặp vét cạn và Big-O

- Bản vét cạn thử tối đa $\frac{n(n-1)}{2}$ cặp:
  - $n = 8$: $\frac{8 \times 7}{2} = 28$ cặp.
  - $n = 200.000$: $\frac{200.000 \times 199.999}{2} \approx 2 \times 10^{10}$ cặp.
- Big-O:
  - Vét cạn: thời gian $O(n^2)$, bộ nhớ phụ $O(1)$.
  - Bảng băm duyệt một lượt: thời gian trung bình $O(n)$, bộ nhớ phụ $O(n)$.
