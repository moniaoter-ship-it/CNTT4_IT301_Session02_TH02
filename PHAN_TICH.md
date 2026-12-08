# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng      | Dữ liệu nhập (kiểu)      | Kết quả in ra khi hợp lệ                         | Thông báo trong các bẫy                                          |
| ---------------- | ---------------------------- | ---------------------------------------------------- | -------------------------------------------------------------------- |
| 1. Xem kho sách | ko cần nhập                | Hiển thị danh sách và tổng giá trị kho.       | Không có bẫy                                                      |
| 2. Nhập sách   | Mã, tên, giá, số lượng | Mã cũ cộng số lượng, mã mới thêm sách.     | Mã/tên trống, mã trùng, giá hoặc số lượng không hợp lệ. |
| 3. Bán sách    | Mã, số lượng             | Trừ số lượng tồn và báo số cuốn còn lại   | Mã ko tồn tại, không đủ sách, số lượng không hợp lệ.   |
| 4. Top 3         | Ko cần nhập                | Hiển thị 3 sách có số lượng tồn nhiều nhất | Nếu bằng số lượng thì giữ thứ tự ban đầu.                 |
| Menu             | Lựa chọn (str)             | Thực hiện chức năng tương ứng                 | Lựa chọn ko hợp lệ, vui lòng nhập số từ 1 đến 5.          |

## 2. Luồng chương trình

1. Bước 1: Tạo danh sách sách bằng make_books().
2. Bước 2: Hiển thị menu và nhập lựa chọn.
3. Bước 3: Kiểm tra lựa chọn và thực hiện chức năng tương ứng.
4. Bước 4: Nhập sách, bán sách hoặc xem top 3 theo yêu cầu.
5. Bước 5: Nếu nhập sai thì thông báo lỗi.
6. Bước 6: Lặp lại menu cho đến khi chọn 5 để thoát.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Em tạo danh sách phụ để sắp xếp top 3, tránh làm thay đổi thứ tự kho sách ban đầu. Nếu số lượng tồn bằng nhau thì giữ nguyên thứ tự cũ. Cách này cần thêm bộ nhớ **O(n)**.

## 4. Big-O

| Chức năng      | Big-O thời gian | Lý do                                            |
| ---------------- | ---------------- | ------------------------------------------------- |
| 1. Xem kho sách | O(n)             | Duyệt danh sách để hiển thị và tính tổng |
| 2. Nhập sách   | O(n)             | Tìm mã sách trong kho                          |
| 3. Bán sách    | O(n)             | Tìm mã sách trước khi bán                   |
| 4. Top 3         | O(n log n)       | Sắp xếp danh sách phụ theo số lượng tồn   |
