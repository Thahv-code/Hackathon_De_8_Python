transport_list = [
    {
        "id": "XE001",
        "bien_so": "29C-12345",
        "dinh_muc": "12",
        "so_km": "500",
        "tong_tieu_thu": "65",
        "chenh_lech": "5.0",
        "trang_thai": "Tiêu hao cao",
    }
]


def phan_loai(chenh_lech):
    if chenh_lech < 0:
        return "Tiết kiệm"
    elif chenh_lech < 2:
        return "Tiêu chuẩn"
    elif chenh_lech < 8:
        return "Tiêu hao cao"
    else:
        return "Thất thoát"


def display_list(transports):
    print("=== Danh sách đội xe ===")
    print(
        f"{'ID':<6} | {'Biển số':<12} | {'Định mức':<8} | {'Số km':<6} | {'Nhiên liệu tiêu thụ':<20} | {'Chênh lệch':<10} | {'Trạng thái'}"
    )
    for item in transports:
        print(
            f"{item['id']:<6} | {item['bien_so']:<12} | {item['dinh_muc']:<8} | {item['so_km']:<6} | {item['tong_tieu_thu']:<20} | {item['chenh_lech']:<10} | {item['trang_thai']}"
        )
    print()


def add_car(transports):
    id = input("Nhập id xe mới: ").strip().upper()
    bien_so = input("Nhập biển số: ")
    dinh_muc = input("Nhập định mức lý thuyết: ")
    so_km = input("Nhập số km đã di chuyển: ")
    tong_tieu_thu = input("Nhập tổng nhiên liệu tiêu thụ thực tế: ")

    tieu_thu_ly_thuyet = (float(so_km) * float(dinh_muc)) / 100
    chenh_lech = float(tong_tieu_thu) - tieu_thu_ly_thuyet
    trang_thai = phan_loai(chenh_lech)

    new_car = {
        "id": id,
        "bien_so": bien_so,
        "dinh_muc": dinh_muc,
        "so_km": so_km,
        "tong_tieu_thu": tong_tieu_thu,
        "chenh_lech": str(round(chenh_lech, 2)),
        "trang_thai": trang_thai,
    }
    transports.append(new_car)
    print(f"Xe {id} đã được thêm vào hệ thống")


def update_hanh_trinh(transports):
    id = input("Nhập mã xe cần cập nhật: ").strip().upper()
    car_found = False

    for item in transports:
        if item["id"] == id:
            car_found = True
            print(f"Cập nhật xe: {id}")

            dinh_muc_moi = input("Nhập định mức lý thuyết mới: ").strip()
            so_km_moi = input("Nhập tổng số km đã di chuyển mới: ").strip()
            tong_tieu_thu_moi = input(
                "Nhập tổng nhiên liệu tiêu thụ thực tế mới: "
            ).strip()

            tieu_thu_ly_thuyet = (float(so_km_moi) * float(dinh_muc_moi)) / 100
            chenh_lech_moi = float(tong_tieu_thu_moi) - tieu_thu_ly_thuyet
            trang_thai_moi = phan_loai(chenh_lech_moi)

            item["dinh_muc"] = dinh_muc_moi
            item["so_km"] = so_km_moi
            item["tong_tieu_thu"] = tong_tieu_thu_moi
            item["chenh_lech"] = str(round(chenh_lech_moi, 2))
            item["trang_thai"] = trang_thai_moi

            print(
                f"Cập nhật thành công"
            )
            break
    if not car_found:
        print(f"Không tìm thấy xe với mã {id}")


def delete_car(transports):
    id = input("Nhập mã xe cần xóa: ").strip().upper()
    car_found = False

    for item in transports:
        if item["id"] == id:
            car_found = True
            confirm = (
                input(
                    f"Bạn có chắc muốn xóa phương tiện này khỏi đội xe không? (Y/N): "
                )
                .strip()
                .upper()
            )
            if confirm == "Y":
                transports.remove(item)
                print(f"Xe {id} đã được xóa khỏi hệ thống")
            else:
                print("Hủy bỏ xóa xe")
            break
    if not car_found:
        print(f"Không tìm thấy xe với mã {id}")


def tim_kiem(transports):
    keyword = input("Nhập mã xe: ").strip()
    ket_qua = []

    for item in transports:
        if item["id"] == keyword.upper() or keyword.lower() in item["bien_so"].lower():
            ket_qua.append(item)

    if ket_qua:
        print("=== Kết quả tìm kiếm ===")
        print(
            f"{'ID':<6} | {'Biển số':<12} | {'Định mức':<8} | {'Số km':<6} | {'Nhiên liệu tiêu thụ':<20} | {'Chênh lệch':<10} | {'Trạng thái'}"
        )
        for item in ket_qua:
            print(
                f"{item['id']:<6} | {item['bien_so']:<12} | {item['dinh_muc']:<8} | {item['so_km']:<6} | {item['tong_tieu_thu']:<20} | {item['chenh_lech']:<10} | {item['trang_thai']}"
            )
        print()
    else:
        print(f"Không tìm thấy phương tiện với từ khóa '{keyword}'")


def thong_ke_hieu_suat(transports):
    tiet_kiem = tieu_chuan = tieu_hao_cao = qua_tai = 0

    for item in transports:
        trang_thai = item["trang_thai"]
        if trang_thai == "Tiết kiệm":
            tiet_kiem += 1
        elif trang_thai == "Tiêu chuẩn":
            tieu_chuan += 1
        elif trang_thai == "Tiêu hao cao":
            tieu_hao_cao += 1
        elif trang_thai == "Thất thoát":
            qua_tai += 1

    print("=== Thống kê hiệu suất hạm đội ===")
    print(f"Tiết kiệm       : {tiet_kiem}")
    print(f"Tiêu chuẩn      : {tieu_chuan}")
    print(f"Tiêu hao cao    : {tieu_hao_cao}")
    print(f"Thất thoát      : {qua_tai}")


while True:
    choice = input("""
            ==== Quản lý danh sách phương tiện ===
            1. Hiển thị danh sách đội xe
            2. Bổ sung xe mới vào đội
            3. Cập nhật nhật ký hành trình
            4. Xóa xe khỏi đội quản lý      
            5. Tìm kiếm phương tiện
            6. Thống kê hiệu suất
            7. Phân loại hiệu suất
            8. Thoát
            
            Nhập lựa chọn của bạn: """)
    match choice:
        case "1":
            display_list(transport_list)
        case "2":
            add_car(transport_list)
        case "3":
            update_hanh_trinh(transport_list)
        case "4":
            delete_car(transport_list)
        case "5":
            tim_kiem(transport_list)
        case "6":
            thong_ke_hieu_suat(transport_list)
        case "8":
            break
        case _:
            print("Lựa chọn không hợp lệ")
