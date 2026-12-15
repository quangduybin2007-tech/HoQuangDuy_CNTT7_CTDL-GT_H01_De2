"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_phut(ds_phut):
    """Tổng số phút khám trong list ds_phut, tính bằng đệ quy.
    Ví dụ: tong_phut([20, 35, 15]) trả 70; tong_phut([]) trả 0."""
    if ds_phut == []:
        return 0;
    return ds_phut[0] + tong_phut(ds_phut[1:]);
    pass


def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("SCS") trả True; la_doi_xung("SC") trả False."""
    # SUA_LOI
    n = 0
    m= -1
    if ma[n] != ma[m]:
        return False
    n = n + 1
    m = m - 1
    return la_doi_xung(ma[n:m])