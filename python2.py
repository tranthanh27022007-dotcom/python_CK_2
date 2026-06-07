players = []

def tinh_diem_danh_hieu(ban_thang, kien_tao):
    diem = (ban_thang * 2) + kien_tao

    if diem > 40:
        danh_hieu = "Vàng"
    elif diem > 20:
        danh_hieu = "Bạc"
    else:
        danh_hieu = "Đồng"

    return diem, danh_hieu

def hien_thi_ds():
    if len(players) == 0:
        print("Danh sách trống!")
        return

    print("\nDANH SÁCH CẦU THỦ")
    print("-" * 90)

    for ct in players:
        print(
            ct["ma_ct"],
            ct["ten"],
            ct["so_tran"],
            ct["ban_thang"],
            ct["kien_tao"],
            ct["diem_thanh_tich"],
            ct["danh_hieu"]
        )

def them_cau_thu():

    ma = input("Nhập mã cầu thủ: ")

    for ct in players:
        if ct["ma_ct"] == ma:
            print("Mã đã tồn tại!")
            return

    ten = input("Nhập tên cầu thủ: ")

    so_tran = int(input("Nhập số trận: "))
    ban_thang = int(input("Nhập bàn thắng: "))
    kien_tao = int(input("Nhập kiến tạo: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Dữ liệu phải >= 0")
        return

    diem, danh_hieu = tinh_diem_danh_hieu(
        ban_thang,
        kien_tao
    )

    player = {
        "ma_ct": ma,
        "ten": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    }

    players.append(player)

    print("Thêm thành công!")

def cap_nhat():

    ma = input("Nhập mã cầu thủ cần cập nhật: ")

    for ct in players:

        if ct["ma_ct"] == ma:

            ct["ban_thang"] = int(
                input("Nhập bàn thắng mới: ")
            )

            ct["kien_tao"] = int(
                input("Nhập kiến tạo mới: ")
            )

            diem, danh_hieu = tinh_diem_danh_hieu(
                ct["ban_thang"],
                ct["kien_tao"]
            )

            ct["diem_thanh_tich"] = diem
            ct["danh_hieu"] = danh_hieu

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy cầu thủ!")

def xoa_cau_thu():

    ma = input("Nhập mã cầu thủ cần xóa: ")

    for ct in players:

        if ct["ma_ct"] == ma:

            xac_nhan = input(
                "Bạn có chắc muốn xóa? (y/n): "
            )

            if xac_nhan.lower() == "y":
                players.remove(ct)
                print("Đã xóa!")

            return

    print("Không tìm thấy cầu thủ!")

def tim_kiem():

    tu_khoa = input(
        "Nhập tên hoặc mã cầu thủ: "
    ).lower()

    tim_thay = False

    for ct in players:

        if (tu_khoa in ct["ten"].lower()
                or tu_khoa == ct["ma_ct"].lower()):

            print(ct)
            tim_thay = True

    if not tim_thay:
        print("Không tìm thấy!")

def sap_xep():

    print("1. Theo điểm thành tích")
    print("2. Theo bàn thắng")

    chon = input("Chọn: ")

    n = len(players)

    if chon == "1":

        for i in range(n):
            for j in range(n - i - 1):

                if players[j]["diem_thanh_tich"] < players[j + 1]["diem_thanh_tich"]:
                    players[j], players[j + 1] = players[j + 1], players[j]

        print("Đã sắp xếp theo điểm!")

    elif chon == "2":

        for i in range(n):
            for j in range(n - i - 1):

                if players[j]["ban_thang"] < players[j + 1]["ban_thang"]:
                    players[j], players[j + 1] = players[j + 1], players[j]

        print("Đã sắp xếp theo bàn thắng!")

def thong_ke_danh_hieu():

    vang = 0
    bac = 0
    dong = 0

    for ct in players:

        if ct["danh_hieu"] == "Vàng":
            vang += 1

        elif ct["danh_hieu"] == "Bạc":
            bac += 1

        else:
            dong += 1

    print("Vàng:", vang)
    print("Bạc:", bac)
    print("Đồng:", dong)

def thong_ke_so_luong():
    thong_ke_danh_hieu()

def nhieu_it_nhat():

    if len(players) == 0:
        print("Danh sách trống!")
        return

    max_diem = players[0]["diem_thanh_tich"]
    min_diem = players[0]["diem_thanh_tich"]

    for ct in players:

        if ct["diem_thanh_tich"] > max_diem:
            max_diem = ct["diem_thanh_tich"]

        if ct["diem_thanh_tich"] < min_diem:
            min_diem = ct["diem_thanh_tich"]

    print("\nCầu thủ nhiều thành tích nhất:")

    for ct in players:
        if ct["diem_thanh_tich"] == max_diem:
            print(ct)

    print("\nCầu thủ ít thành tích nhất:")

    for ct in players:
        if ct["diem_thanh_tich"] == min_diem:
            print(ct)

while True:

    print("\n===== QUẢN LÝ CẦU THỦ =====")
    print("1. Hiển thị danh sách")
    print("2. Thêm cầu thủ")
    print("3. Cập nhật cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm")
    print("6. Sắp xếp")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng theo danh hiệu")
    print("9. Nhiều và ít danh hiệu nhất")
    print("0. Thoát")

    chon = input("Nhập lựa chọn: ")

    if chon == "1":
        hien_thi_ds()

    elif chon == "2":
        them_cau_thu()

    elif chon == "3":
        cap_nhat()

    elif chon == "4":
        xoa_cau_thu()

    elif chon == "5":
        tim_kiem()

    elif chon == "6":
        sap_xep()

    elif chon == "7":
        thong_ke_danh_hieu()

    elif chon == "8":
        thong_ke_so_luong()

    elif chon == "9":
        nhieu_it_nhat()

    elif chon == "0":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")