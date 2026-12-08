"""Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

"""Các hàm xử lý kho sách Fahasa."""
SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    books = []

    for book in SAMPLE_BOOKS:
        books.append(book.copy())

    return books


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def total_stock_value(books):
    total_quantity = 0
    total_value = 0

    for book in books:
        total_quantity += book[2]
        total_value += book[2] * book[3]

    return len(books), total_quantity, total_value


def find_book(books, code):
    code = code.strip().upper()

    for book in books:
        if book[0] == code:
            return book

    return None


def add_book(books, code, name, price, quantity):
    code = code.strip().upper()
    name = name.strip()

    if code == "":
        raise ValueError("Mã sách không được để trống")

    if find_book(books, code) is not None:
        raise ValueError(f"Mã sách {code} đã tồn tại")

    if name == "":
        raise ValueError("Tên sách không được để trống")

    try:
        price = int(price)
    except ValueError:
        raise ValueError("Giá bán phải là số nguyên dương")

    if price < 0:
        raise ValueError("Giá bán phải là số nguyên dương")

    try:
        quantity = int(quantity)
    except ValueError:
        raise ValueError("Số lượng phải là số nguyên dương")

    if quantity <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    new_book = [code, name, quantity, price]
    books.append(new_book)

    return new_book


def import_book(books, code, quantity):
    code = code.strip().upper()
    book = find_book(books, code)

    if book is None:
        return None

    quantity = int(quantity)

    if quantity <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    book[2] = quantity

    return book


def sell_book(books, code, quantity):
    code = code.strip().upper()
    book = find_book(books, code)

    if book is None:
        raise ValueError(f"Mã sách {code} không có trong kho")

    quantity = int(quantity)

    if quantity <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    if quantity > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    book[2] -= quantity

    return book


def top_books(books):
    sorted_books = []

    for book in books:
        sorted_books.append(book)

    sorted_books.sort(key=lambda x: x[2])

    return sorted_books[:3]
