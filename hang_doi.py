"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng thú cưng chờ tắm của cửa hàng PetJoy.

Thú cưng đến trước được tắm trước. Mỗi phần tử trong hàng là mã thú cưng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (thú cưng sắp được tắm)
        self.tail = None    # node cuối hàng (thú cưng vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        new = Node(value)
        if self.tail is None :
            self.head = new
        else :
            self.tail.next = new
        self.tail = new
        self._size += 1
        
    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        if self.head is None :
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.value
        self._size -=1
        if self.head is None :
            self.tail = None
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Thú cưng có mã thú cưng value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        prev = None 
        current = self.head
        while current is not None :
            if current.value  == value :
                if prev is None :
                    self.head = current.next
                else :
                    prev.next = current.next 
                if current is self.tail :
                    self.tail = prev 
                self._size -= 1
                return True
            prev = current
            current = current.next
        return False
    


