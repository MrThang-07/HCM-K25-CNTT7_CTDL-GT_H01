"""Mục 4.1: các hàm có sẵn của hệ thống cửa hàng PetJoy. Không sửa file này.

Mỗi thú cưng là một dict, ví dụ {"ma_thu_cung": "PJ-305", "giong": "Poodle", "can_nang": 6}.
n là số thú cưng trong danh sách.
"""


def tim_thu_cung(ds_thu_cung, ma_thu_cung):
    """Trả về chỉ số của thú cưng có mã thú cưng ma_thu_cung, không có thì trả None."""
    for i in range(len(ds_thu_cung)):
        if ds_thu_cung[i]["ma_thu_cung"] == ma_thu_cung:
            return i
    return None


def loc_trung(ds_thu_cung):
    """Trả về list mã thú cưng, bỏ các mã thú cưng bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for thu_cung in ds_thu_cung:
        if thu_cung["ma_thu_cung"] not in ket_qua:
            ket_qua.append(thu_cung["ma_thu_cung"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng thú cưng ở đầu danh sách chờ vào phòng tắm cho đến khi hết thú cưng."""
    da_goi = []
    while len(ds_cho) > 0:
        thu_cung = ds_cho.pop(0)
        da_goi.append(thu_cung["ma_thu_cung"])
    return da_goi
