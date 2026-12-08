
# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng             | Dữ liệu nhập (kiểu)               | Kết quả in ra khi hợp lệ                  | Thông báo trong các bẫy                                                                       |
| --------------------- | --------------------------------- | ----------------------------------------- | --------------------------------------------------------------------------------------------- |
| Xem toàn bộ danh sách | Lựa chọn (str): `1`               | Hiển thị danh sách khách và tổng số khách | Danh sách rỗng vẫn hiển thị `None`, tổng 0 khách                                              |
| Xem một trang         | Lựa chọn (str): `2`, vị trí (str) | Hiển thị tối đa 3 khách, kèm vị trí       | Không phải số nguyên: `Vị trí phải là số nguyên`; ngoài khoảng: `Vị trí phải từ 1 đến <n>`    |
| Khách đặt cọc         | Mã khách (str), ví dụ `kh106`     | `Đã nhận cọc của KH106, vị trí 6.`        | Sai mã: `Mã khách phải có dạng KH và 3 chữ số`; trùng mã: `Khách KH106 đã có trong danh sách` |
| Chèn khách ưu tiên    | Mã khách (str), vị trí (str)      | Thông báo mã khách và vị trí được chèn    | Sai mã, trùng mã hoặc vị trí không hợp lệ                                                     |
| Hủy suất theo vị trí  | Vị trí (str)                      | Thông báo mã khách và vị trí đã hủy       | Danh sách rỗng: `Danh sách đặt cọc đang trống`; vị trí sai hoặc ngoài khoảng                  |
| Thoát                 | Lựa chọn (str): `5`               | `Đã thoát chương trình.`                  | Không có                                                                                      |
| Menu chính            | Lựa chọn (str)                    | Thực hiện chức năng tương ứng             | `Lỗi: Vui lòng chọn chức năng từ 1 đến 5.`                                                    |
| Menu xem danh sách    | Lựa chọn (str): `1` hoặc `2`      | Xem toàn bộ hoặc một trang                | `Lựa chọn không hợp lệ.`                                                                      |

## 2. Luồng chương trình

### 2.1. Khởi tạo

- Gọi `make_list()` để tạo danh sách liên kết đơn.
- Danh sách ban đầu gồm KH101, KH102, KH103, KH104, KH105.
- `head` trỏ đến KH101.
- `tail` trỏ đến KH105.

### 2.2. Luồng menu chính

1. Hiển thị menu chính.
2. Nhập lựa chọn từ 1 đến 5.
3. Kiểm tra lựa chọn:
   - Chọn 1: Hiển thị menu xem danh sách.
   - Chọn 2: Nhập mã khách, kiểm tra mã và thêm vào cuối.
   - Chọn 3: Nhập mã khách, kiểm tra mã rồi nhập vị trí và chèn khách.
   - Chọn 4: Nhập vị trí và hủy suất.
   - Chọn 5: Kết thúc chương trình.
4. Nếu dữ liệu không hợp lệ, in thông báo lỗi.
5. Quay lại menu chính nếu chưa chọn thoát.

### 2.3. Các hàm nghiệp vụ

| Hàm                       | Luồng xử lý                                                               |
| ------------------------- | ------------------------------------------------------------------------- |
| `count()`                 | Duyệt từ head, tăng biến đếm cho đến khi gặp None                         |
| `add_last(value)`         | Tạo node mới, nối sau tail rồi cập nhật tail                              |
| `get(index)`              | Duyệt từ head đến chỉ số cần lấy                                          |
| `insert_at(index, value)` | Kiểm tra chỉ số, xử lý riêng vị trí đầu, giữa và cuối                     |
| `remove_at(index)`        | Kiểm tra chỉ số, tìm node cần xóa, nối lại liên kết và cập nhật head/tail |
| `check_code()`            | Xóa khoảng trắng, chuyển chữ hoa, kiểm tra định dạng và mã trùng          |
| `parse_position()`        | Chuyển dữ liệu thành số nguyên, kiểm tra giới hạn                         |
| `deposit()`               | Kiểm tra mã, thêm cuối danh sách và trả về mã cùng vị trí                 |
| `prioritize()`            | Kiểm tra mã trước, kiểm tra vị trí sau, chèn node                         |
| `cancel_at()`             | Kiểm tra danh sách, kiểm tra vị trí rồi xóa node                          |
| `page()`                  | Kiểm tra vị trí bắt đầu, duyệt và lấy tối đa 3 khách                      |

## 3. Sơ đồ con trỏ khi chèn, hủy

Quy ước:
- `head`: node đầu tiên.
- `tail`: node cuối cùng.
- `next`: liên kết đến node tiếp theo.
- `None`: không trỏ đến node nào.

### 3.1. Chèn ở đầu danh sách (vị trí 1)

Trước khi chèn KH106:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> None
                  ^
                  |
                 tail
```

Sau khi chèn KH106:

```text
head
 |
 v
KH106 -> KH101 -> KH102 -> KH103 -> None
                           ^
                           |
                          tail
```

Thay đổi con trỏ:
- `KH106.next` trỏ đến node KH101 cũ.
- `head` cập nhật sang KH106.
- `tail` không thay đổi.

### 3.2. Chèn ở giữa danh sách (vị trí 3)

Trước khi chèn KH106:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> KH104 -> None
                                  ^
                                  |
                                 tail
```

Sau khi chèn KH106:

```text
head
 |
 v
KH101 -> KH102 -> KH106 -> KH103 -> KH104 -> None
                                           ^
                                           |
                                          tail
```

Thay đổi con trỏ:
- `KH106.next` trỏ đến KH103.
- `KH102.next` cập nhật sang KH106.
- `head` và `tail` không thay đổi.

### 3.3. Chèn ở cuối danh sách (vị trí n+1)

Trước khi chèn KH106:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> None
                  ^
                  |
                 tail
```

Sau khi chèn KH106:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> KH106 -> None
                            ^
                            |
                           tail
```

Thay đổi con trỏ:
- `KH103.next` trỏ đến KH106.
- `tail` cập nhật sang KH106.
- `head` không thay đổi.

### 3.4. Hủy node cuối danh sách (vị trí n)

Trước khi hủy KH103:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> None
                  ^
                  |
                 tail
```

Sau khi hủy KH103:

```text
head
 |
 v
KH101 -> KH102 -> None
         ^
         |
        tail
```

Thay đổi con trỏ:
- Tìm node đứng trước KH103 là KH102.
- `KH102.next` cập nhật thành None.
- `tail` cập nhật sang KH102.
- Nếu chỉ còn một node và xóa node đó, cả `head` và `tail` đều cập nhật thành None.

## 4. Số node đi qua và Big-O

Gọi n là tổng số node trong danh sách, k là vị trí người dùng nhập (đếm từ 1).

| Phương thức               | Số node đi qua (vị trí k)                                           | Big-O |
| ------------------------- | ------------------------------------------------------------------- | ----- |
| `count()`                 | n node                                                              | O(n)  |
| `add_last()`              | 0 node, sử dụng trực tiếp tail                                      | O(1)  |
| `get(index)`              | Tối đa index + 1 node, tương ứng k node                             | O(n)  |
| `insert_at(0)`            | 0 node                                                              | O(1)  |
| `insert_at(index)` ở giữa | k - 1 node để tìm node đứng trước vị trí chèn                       | O(n)  |
| `insert_at(n)` ở cuối     | n - 1 node để tìm node đứng trước vị trí chèn                       | O(n)  |
| `remove_at(0)`            | 0 node                                                              | O(1)  |
| `remove_at(index)` ở giữa | k - 1 node để tìm node đứng trước node cần xóa                      | O(n)  |
| `remove_at(n-1)` ở cuối   | n - 1 node để tìm node đứng trước node cuối                         | O(n)  |
| `page()`                  | Tối đa n node, gồm cả bước tìm vị trí bắt đầu và lấy tối đa 3 khách | O(n)  |

Lưu ý:
- `insert_at()` và `remove_at()` trong code gọi `count()` để kiểm tra chỉ số trước khi duyệt tìm vị trí.
- Vì vậy, ngay cả khi chèn hoặc xóa ở đầu danh sách, tổng thời gian thực tế của hai phương thức này là O(n) do bước `count()`.
- Nếu không cần đếm trước để kiểm tra phạm vi và xử lý trực tiếp vị trí đầu, thao tác đầu danh sách có thể đạt O(1).

## 5. So với list Python

| Tiêu chí                     | Danh sách liên kết đơn                   | List Python                                   |
| ---------------------------- | ---------------------------------------- | --------------------------------------------- |
| Cách lưu trữ                 | Các node liên kết bằng con trỏ next      | Các phần tử được lưu trong vùng nhớ liên tiếp |
| Truy cập phần tử theo chỉ số | O(n), phải duyệt từ head                 | O(1), truy cập trực tiếp                      |
| Thêm đầu danh sách           | O(1) nếu xử lý trực tiếp head            | O(n), phải dịch chuyển các phần tử            |
| Thêm cuối danh sách          | O(1) khi có tail                         | O(1) trung bình                               |
| Xóa đầu danh sách            | O(1) nếu xử lý trực tiếp head            | O(n), phải dịch chuyển các phần tử            |
| Chèn giữa                    | O(n) để tìm vị trí, O(1) để nối node     | O(n), phải dịch chuyển phần tử                |
| Xóa giữa                     | O(n) để tìm vị trí, O(1) để nối lại node | O(n), phải dịch chuyển phần tử                |
| Bộ nhớ                       | Mỗi node cần thêm vùng nhớ lưu next      | Không cần con trỏ next cho từng phần tử       |

### Kết luận

- Danh sách liên kết đơn phù hợp khi cần chèn hoặc xóa ở đầu danh sách thường xuyên.
- Có `head` và `tail` giúp thêm đầu và thêm cuối nhanh nếu thao tác trực tiếp, không cần duyệt.
- Nhược điểm là không thể truy cập trực tiếp theo chỉ số, phải duyệt từ đầu danh sách.
- List Python phù hợp khi cần truy cập phần tử theo chỉ số nhanh.
- Bài CellphoneS sử dụng danh sách liên kết đơn để luyện tập cách quản lý node, con trỏ `head`, `tail` và liên kết `next`.
