"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""

from kho_sach import make_books, money, format_book, total_stock_value, find_book, import_book, add_book, sell_book, top_books


def show_menu():
    """In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def main():
    books = make_books()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem kho sách
        if choice == "1":
            for index, book in enumerate(books):
                print(f"{index + 1}. {format_book(book)}")

            total = total_stock_value(books)

            print(
                f"Tổng: {total[0]} đầu sách, {total[1]} cuốn, "
                f"trị giá {money(total[2])}"
            )

        # Chức năng 2: Nhập sách
        elif choice == "2":
            code = input("Mã sách: ").strip()
            book = find_book(books, code)

            if book is not None:
                print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
                quantity = input("Số lượng nhập thêm: ")

                try:
                    book = import_book(books, code, quantity)
                    print(f"Đã cộng thêm sách. Tồn mới: {book[2]}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            else:
                name = input("Tên sách: ")
                price = input("Giá bán (đồng): ")
                quantity = input("Số lượng nhập: ")

                try:
                    book = add_book(books, code, name, price, quantity)
                    print(
                        f"Đã thêm sách mới {book[0]}. "
                        f"Kho có {len(books)} đầu sách."
                    )
                except ValueError as error:
                    print(f"Lỗi: {error}")

        # Chức năng 3: Bán sách
        elif choice == "3":
            code = input("Mã sách: ")
            quantity = input("Số lượng bán: ")

            try:
                book = sell_book(books, code, quantity)
                print(f"Đã bán sách. Tồn còn {book[2]} cuốn.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Top 3 sách tồn nhiều nhất
        elif choice == "4":
            print("Top 3 sách tồn nhiều nhất:")

            result = top_books(books)

            for index, book in enumerate(result):
                print(f"{index + 1}. {format_book(book)}")

        # Chức năng 5: Thoát
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
