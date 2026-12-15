"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()
    for ma in ["PJ-101", "PJ-102", "PJ-103"]:
        q.enqueue(ma)

    # Thú cưng cuối hàng rời hàng
    assert q.roi_hang("PJ-103") is True
    assert q.to_list() == ["PJ-101", "PJ-102"]
    assert q.size() == 2
    # tail phải lùi về thú cưng liền trước
    assert q.tail is not None and q.tail.value == "PJ-102"
    assert q.tail.next is None

    # Thêm 1 thú cưng mới: phải nối đúng sau PJ-102 (nếu quên cập nhật tail
    # thì PJ-104 sẽ bị mất khỏi hàng)
    q.enqueue("PJ-104")
    assert q.to_list() == ["PJ-101", "PJ-102", "PJ-104"]
    assert q.size() == 3
    assert q.tail.value == "PJ-104"


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()
    q.enqueue("PJ-201")
    q.enqueue("PJ-202")

    # Thú cưng đầu hàng rời hàng
    kq = q.roi_hang("PJ-201")
    assert kq is True
    assert q.to_list() == ["PJ-202"]
    assert q.size() == 1
    # head phải tiến lên node kế tiếp
    assert q.head is not None and q.head.value == "PJ-202"
    assert q.peek() == "PJ-202"

    # dequeue() tiếp theo phải lấy đúng thú cưng mới ở đầu hàng
    assert q.dequeue() == "PJ-202"
    assert q.is_empty()
    assert q.head is None and q.tail is None
    assert q.size() == 0
