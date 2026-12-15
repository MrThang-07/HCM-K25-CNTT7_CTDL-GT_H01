"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_can_nang(ds_can_nang):
    """Tổng cân nặng (kg) trong list ds_can_nang, tính bằng đệ quy.
    Ví dụ: tong_can_nang([6, 12, 4]) trả 22; tong_can_nang([]) trả 0."""
    if len(ds_can_nang) == 0:
        return 0 
    return ds_can_nang[0] + tong_can_nang(ds_can_nang[1:])


def la_doi_xung(ma):
    """Mã quà tặng đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("PJP") trả True; la_doi_xung("PJ") trả False."""
    # SUA_LOI
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
