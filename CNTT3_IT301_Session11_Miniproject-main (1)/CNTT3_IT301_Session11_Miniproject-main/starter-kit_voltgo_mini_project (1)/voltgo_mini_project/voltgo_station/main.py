"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""

from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def xe_den(tram):
    bien_so_text = input("Biển số: ")
    pin_text = input("Phần trăm pin: ")
    loai, bien_so = tram.xe_den(bien_so_text, pin_text)
    ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
    print(f"Đã xếp {bien_so} vào {ten_hang}.")


def goi_xe(tram):
    bien_so = tram.goi_xe()
    if bien_so is None:
        print("Không có xe đang chờ.")
    else:
        print(f"Mời xe {bien_so} vào trụ sạc.")


def xe_roi_hang(tram):
    bien_so_text = input("Biển số: ")
    if tram.roi_hang(bien_so_text):
        print(f"Xe {chuan_hoa_bien_so(bien_so_text)} đã rời hàng chờ.")
    else:
        print("Lỗi: Không tìm thấy xe trong hàng chờ")


def xem_hang_cho(tram):
    so_uu_tien, so_thuong = tram.so_xe_cho()
    print(f"Ưu tiên ({so_uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
    print(f"Thường ({so_thuong}): {noi(tram.hang_thuong.to_list())}")
    print(f"Vừa gọi: {noi(list(tram.gan_day))}")


def in_lich(lich):
    print(f"Lịch sạc: {noi(lich.ds_lich)}")


def dat_lich(lich):
    bien_so = chuan_hoa_bien_so(input("Biển số: "))
    lich.dat_lich(bien_so)  # trùng lịch thì ValueError, bỏ qua dòng in lịch bên dưới
    print(f"Đã đặt lịch cho {bien_so}.")
    in_lich(lich)


def huy_lich(lich):
    bien_so = chuan_hoa_bien_so(input("Biển số: "))
    if lich.huy_lich(bien_so):
        print(f"Đã huỷ lịch của {bien_so}.")
    else:
        print("Lỗi: Không có lịch của xe này")
    in_lich(lich)


def hoan_tac(lich):
    bien_so = lich.hoan_tac()
    if bien_so is None:
        print("Không có thao tác để hoàn tác.")
    else:
        print(f"Đã hoàn tác thao tác của {bien_so}.")
    in_lich(lich)


def lam_lai(lich):
    bien_so = lich.lam_lai()
    if bien_so is None:
        print("Không có thao tác để làm lại.")
    else:
        print(f"Đã làm lại thao tác của {bien_so}.")
    in_lich(lich)


def tinh_tien():
    text = input("Số kWh: ").strip()
    # Chỉ nhận chữ số 0-9, rồi kiểm tra khoảng 1..200
    if not (text.isascii() and text.isdigit()) or not 1 <= int(text) <= 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    kwh = int(text)
    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")


def do_hieu_nang():
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, ms_list, ms_linked, ms_deque in do_goi_het([20000, 40000, 80000]):
        print(" | ".join([str(n), str(ms_list), str(ms_linked), str(ms_deque)]))


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:  # hết dữ liệu nhập thì thoát cho an toàn
            break
        try:
            # Gọi đúng hàm theo lựa chọn; mọi ValueError in thành "Lỗi: <thông báo>"
            if lua_chon == "1":
                xe_den(tram)
            elif lua_chon == "2":
                goi_xe(tram)
            elif lua_chon == "3":
                xe_roi_hang(tram)
            elif lua_chon == "4":
                xem_hang_cho(tram)
            elif lua_chon == "5":
                dat_lich(lich)
            elif lua_chon == "6":
                huy_lich(lich)
            elif lua_chon == "7":
                hoan_tac(lich)
            elif lua_chon == "8":
                lam_lai(lich)
            elif lua_chon == "9":
                tinh_tien()
            elif lua_chon == "10":
                do_hieu_nang()
            elif lua_chon == "0":
                print("Tạm biệt!")
                print()
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
