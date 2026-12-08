
"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Đếm số node trong danh sách."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def add_last(self, value):
        """Thêm value vào cuối danh sách."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy giá trị node tại chỉ số index."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        current_index = 0

        while current is not None:
            if current_index == index:
                return current.value

            current = current.next
            current_index += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chèn node vào vị trí index."""
        if index < 0 or index > self.count():
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        if index == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            return

        current = self.head
        current_index = 0

        while current_index < index - 1:
            current = current.next
            current_index += 1

        new_node.next = current.next
        current.next = new_node

        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node tại vị trí index."""
        if index < 0 or index >= self.count():
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            removed_value = self.head.value
            self.head = self.head.next

            if self.head is None:
                self.tail = None

            return removed_value

        current = self.head
        current_index = 0

        while current_index < index - 1:
            current = current.next
            current_index += 1

        removed_node = current.next
        removed_value = removed_node.value
        current.next = removed_node.next

        if current.next is None:
            self.tail = current

        return removed_value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()

    for k in range(101, 106):
        customers.add_last("KH%d" % k)

    return customers


def check_code(customers, text):
    """Chuẩn hóa và kiểm tra mã khách."""
    code = text.strip().upper()

    if len(code) != 5 or not code.startswith("KH") or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head

    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")

        current = current.next

    return code


def parse_position(text, largest):
    """Kiểm tra vị trí nhập vào."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return position


def deposit(customers, text):
    """Khách đặt cọc và thêm vào cuối danh sách."""
    code = check_code(customers, text)

    customers.add_last(code)
    position = customers.count()

    return code, position


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí được chọn."""
    code = check_code(customers, text)

    position = parse_position(position_text, customers.count() + 1)

    customers.insert_at(position - 1, code)

    return code, position


def cancel_at(customers, position_text):
    """Hủy suất đặt cọc theo vị trí."""
    total = customers.count()

    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)

    code = customers.remove_at(position - 1)

    return code, position


def page(customers, start_text):
    """Lấy tối đa 3 khách bắt đầu từ vị trí được chọn."""
    total = customers.count()
    start = parse_position(start_text, total)

    result = []
    index = start - 1
    current = customers.head

    while index > 0:
        current = current.next
        index -= 1

    position = start

    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1

    return result
