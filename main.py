"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    i = 0
    while i < len(books):
        print(f"{i + 1}. {format_book(books[i])}")
        i += 1

    book_count, total_qty, total_value = stock_summary(books)
    print(f"Tổng: {book_count} đầu sách, {total_qty} cuốn, trị giá {money(total_value)}")


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""
    code = input("Nhập mã sách: ")
    book = find_book(books, code)

    if book is not None:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
        qty_text = input("Nhập số lượng nhập thêm: ")
        try:
            new_qty = add_stock(book, qty_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đã cộng thêm sách. Tồn mới: {new_qty}.")
        return

    title = input("Nhập tên sách: ")
    price_text = input("Nhập giá bán: ")
    qty_text = input("Nhập số lượng nhập: ")

    try:
        book = add_book(books, code, title, price_text, qty_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã thêm sách mới {book[0]}. Kho có {len(books)} đầu sách.")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Nhập mã sách: ")
    qty_text = input("Nhập số lượng bán: ")

    try:
        book = sell_book(books, code, qty_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    print("Top 3 sách tồn nhiều nhất:")
    top_books = top_stock(books, 3)
    i = 0
    while i < len(top_books):
        print(f"{i + 1}. {format_book(top_books[i])}")
        i += 1


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    books = make_books()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_books(books)
        elif choice == "2":
            receive_menu(books)
        elif choice == "3":
            sell_menu(books)
        elif choice == "4":
            top_menu(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
