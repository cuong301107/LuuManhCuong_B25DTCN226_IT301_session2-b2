# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập dữ liệu | In từng đầu sách, tổng số đầu sách, tổng số cuốn và giá trị tồn | Kho rỗng: `Kho sách đang trống.` |
| 2 | Mã sách; mã mới cần tên, giá và số lượng; mã có sẵn chỉ cần số lượng nhập thêm | Mã có sẵn: `Đã cộng thêm sách. Tồn mới: <n>.`; mã mới: `Đã thêm sách mới <mã>. Kho có <n> đầu sách.` | Mã trống, mã trùng, tên trống, giá hoặc số lượng không phải số nguyên dương: in `Lỗi: <thông báo>`; tồn kho giữ nguyên |
| 3 | Mã sách và số lượng bán (chuỗi) | `Đã bán. <tên sách> còn <n> cuốn.` | Mã không có, số lượng sai hoặc không đủ sách: in `Lỗi: <thông báo>`; tồn kho giữ nguyên |
| 4 | Không nhập dữ liệu | In `Top 3 sách tồn nhiều nhất:` và tối đa 3 đầu sách, nhiều trước; nếu bằng nhau thì giữ thứ tự trong kho | Kho rỗng: `Kho sách đang trống.` |
| Menu | Lựa chọn từ 1 đến 5 (chuỗi) | Gọi đúng chức năng đã chọn; `5` thoát với `Đã đóng sổ kho. Hẹn gặp lại!` | Lựa chọn không phải 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại |

## 2. Luồng chương trình

1. Tạo kho sách bằng `make_books()`
2. In menu chính
3. Đọc lựa chọn và bỏ khoảng trắng hai đầu
4. Với lựa chọn `1`, in danh sách và tổng số đầu sách, số cuốn, giá trị tồn
5. Với lựa chọn `2`, tìm mã sách; mã có sẵn thì cộng số lượng nhập thêm, mã mới thì kiểm tra dữ liệu rồi thêm vào cuối kho
6. Với lựa chọn `3`, tìm sách, kiểm tra số lượng bán và tồn kho; chỉ cập nhật khi dữ liệu hợp lệ
7. Với lựa chọn `4`, chọn tối đa 3 sách có số lượng tồn lớn nhất, giữ thứ tự ban đầu nếu tồn bằng nhau
8. Với lựa chọn `5`, in thông báo kết thúc rồi thoát
9. Với lựa chọn khác, in thông báo không hợp lệ rồi quay lại menu

Mã giả:

```text
books = make_books()
while true:
    show_menu()
    choice = read_line().strip()
    if choice == "1": show_books(books)
    else if choice == "2": receive_menu(books)
    else if choice == "3": sell_menu(books)
    else if choice == "4": top_menu(books)
    else if choice == "5":
        print("Đã đóng sổ kho. Hẹn gặp lại!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
```

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

`top_stock` duyệt kho theo thứ tự ban đầu và chèn mỗi sách vào danh sách kết quả đã sắp theo số lượng tồn giảm dần. Khi số lượng tồn bằng nhau, sách mới được chèn sau các sách có cùng số lượng nên thứ tự trong kho được giữ nguyên. Hàm chỉ tạo danh sách kết quả, không sắp xếp hoặc thay đổi `books`

Với Top 3, mỗi đầu sách được so sánh với tối đa 3 phần tử trong danh sách kết quả: thời gian O(n), bộ nhớ phụ O(1) vì danh sách kết quả không vượt quá 3 sách. Tổng số sách ít hơn 3 thì trả về toàn bộ sách theo thứ tự tồn giảm dần; kho rỗng thì trả về danh sách rỗng

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | O(n) | Duyệt kho để in danh sách và tính tổng |
| 2. Nhập sách | O(n) | Tìm mã trùng hoặc mã đã có trước khi cập nhật/thêm |
| 3. Bán sách | O(n) | Tìm mã sách trong kho |
| 4. Top 3 | O(n) | Duyệt kho, mỗi sách chỉ so với tối đa 3 sách kết quả |
