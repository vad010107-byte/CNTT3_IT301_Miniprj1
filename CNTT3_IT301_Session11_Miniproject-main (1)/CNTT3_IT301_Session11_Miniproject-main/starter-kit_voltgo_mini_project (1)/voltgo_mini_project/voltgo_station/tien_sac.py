"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    # Trường hợp cơ sở: hết điện cần tính hoặc hết bậc giá thì tiền = 0
    if kwh <= 0 or len(bang_gia) == 0:
        return 0
    so_kwh_bac, don_gia = bang_gia[0]
    # Bậc cuối (None) hoặc số kWh còn lại nằm gọn trong bậc này: tính hết ở bậc này
    if so_kwh_bac is None or kwh <= so_kwh_bac:
        return kwh * don_gia
    # Ngược lại: trả đủ tiền bậc này, phần còn lại tính tiếp ở các bậc sau
    return so_kwh_bac * don_gia + tien_sac(kwh - so_kwh_bac, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
