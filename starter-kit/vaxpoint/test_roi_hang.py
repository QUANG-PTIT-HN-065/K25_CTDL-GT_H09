"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue

def _lay_het(q):
    ket_qua = []
    while True:
        try:
            x = q.dequeue()
        except Exception:
            break
        if x is None:
            break
        ket_qua.append(x)
    return ket_qua

def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()  # Thay bằng tên lớp hàng đợi có sẵn trong file
    q.enqueue("K1")
    q.enqueue("K2")
    q.enqueue("K3")

    ket_qua_roi = q.roi_hang("K3")
    q.enqueue("K4")

    assert ket_qua_roi is True
    assert _lay_het(q) == ["K1", "K2", "K4"]


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()  # Thay bằng tên lớp hàng đợi có sẵn trong file
    q.enqueue("K1")
    q.enqueue("K2")

    ket_qua_roi = q.roi_hang("K1")

    assert ket_qua_roi is True
    assert q.dequeue() == "K2"
