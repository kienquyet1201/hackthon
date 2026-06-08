football_players = [
    {
        "id": "CT007",
        "ten": "Nguyen Quang Hai",
        "so_tran": 10,
        "so_ban_thang": 5,
        "so_kien_tao": 4,
        "hieu_suat": 33,
        "phong_do": "Trụ cột đội bóng"
    }
]


def calc_perform_player(match_player, goal_player, assist_player):
    return match_player + goal_player * 3 + assist_player * 2


def display_player(football_players):
    print("\n===== DANH SÁCH CẦU THỦ =====")
    print(f"{'Mã CT':<10} {'Tên Cầu Thủ':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Hiệu suất':<10} {'Phong độ'}")

    for football_player in football_players:
        print(
            f"{football_player['id']:<10}"
            f"{football_player['ten']:<25}"
            f"{football_player['so_tran']:<10}"
            f"{football_player['so_ban_thang']:<12}"
            f"{football_player['so_kien_tao']:<10}"
            f"{football_player['hieu_suat']:<10}"
            f"{football_player['phong_do']}"
        )


def add_player(football_players):

    while True:
        id_player = input("Mời bạn nhập mã cầu thủ: ").upper().strip()

        if id_player == "":
            print("ID không được để trống!")
            continue

        check = False

        for football_player in football_players:
            if football_player["id"] == id_player:
                check = True
                break

        if check:
            print("Mã cầu thủ đã tồn tại!")
        else:
            break

    while True:
        name_player = input("Mời bạn nhập tên cầu thủ: ").strip()

        if name_player == "":
            print("Tên không được để trống!")
        else:
            break

    while True:
        try:
            match_player = int(input("Mời bạn nhập số trận thi đấu: "))
            if match_player < 0:
                print("Số trận phải >= 0")
                continue

            goal_player = int(input("Mời bạn nhập số bàn thắng: "))
            if goal_player < 0:
                print("Số bàn thắng phải >= 0")
                continue

            assist_player = int(input("Mời bạn nhập số kiến tạo: "))
            if assist_player < 0:
                print("Số kiến tạo phải >= 0")
                continue

            break

        except ValueError:
            print("Lỗi! Chỉ được nhập số nguyên.")

    perform_player = calc_perform_player(
        match_player,
        goal_player,
        assist_player
    )
    if perform_player > 50:
        performance_player = "Ngôi sao đẳng cấp"
    elif perform_player >= 30 and perform_player < 50:
        performance_player = "Trụ cột đội bóng"
    elif perform_player >= 15 and perform_player < 30:
        performance_player = "Dự bị chiến lược"
    elif perform_player >= 0 and perform_player < 15:
        performance_player = "Cần thanh lý / Cho mượn"

    football_players.append(
        {
            "id": id_player,
            "ten": name_player,
            "so_tran": match_player,
            "so_ban_thang": goal_player,
            "so_kien_tao": assist_player,
            "hieu_suat": perform_player,
            "phong_do": performance_player
        }
    )

    print("Thêm cầu thủ thành công!")

def update_player(football_players):
    ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").upper().strip()

    for player in football_players:
        if player["id"] == ma_ct:

            while True:
                try:
                    so_tran = int(input("Nhập số trận mới: "))
                    so_ban_thang = int(input("Nhập số bàn thắng mới: "))
                    so_kien_tao = int(input("Nhập số kiến tạo mới: "))

                    if so_tran < 0 or so_ban_thang < 0 or so_kien_tao < 0:
                        print("Dữ liệu phải >= 0")
                        continue

                    break

                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            hieu_suat = so_tran + so_ban_thang * 3 + so_kien_tao * 2

            perform_player = calc_perform_player(
                    so_tran,
                    so_ban_thang,
                    so_kien_tao
                )
            if perform_player > 50:
                performance_player = "Ngôi sao đẳng cấp"
            elif perform_player >= 30 and perform_player < 50:
                performance_player = "Trụ cột đội bóng"
            elif perform_player >= 15 and perform_player < 30:
                performance_player = "Dự bị chiến lược"
            elif perform_player >= 0 and perform_player < 15:
                performance_player = "Cần thanh lý / Cho mượn"
            player["so_tran"] = so_tran
            player["so_ban_thang"] = so_ban_thang
            player["so_kien_tao"] = so_kien_tao
            player["hieu_suat"] = perform_player
            player["phong_do"] = performance_player

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy cầu thủ!")
def delete_player(football_players):
    ma_ct = input("Nhập mã cầu thủ cần xóa: ").upper().strip()

    for player in football_players:
        if player["id"] == ma_ct:

            confirm = input(
                f"Bạn có chắc muốn xóa {player['ten']} ? (Y/N): "
            ).upper()

            if confirm == "Y":
                football_players.remove(player)
                print("Xóa thành công!")
            else:
                print("Đã hủy xóa!")

            return

    print("Không tìm thấy cầu thủ!")

def avalua_player(football_players):
    ngoi_sao = 0
    tru_cot = 0
    du_bi = 0
    can_thanh_ly = 0

while True:
    print("""
==== QUẢN LÝ DANH SÁCH CẦU THỦ ====
1. Hiển thị danh sách cầu thủ
2. Tiếp nhận cầu thủ mới
3. Cập nhật thông tin
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thống kê phân loại phong độ
7. Đánh giá phong độ tự động
8. Thoát
""")

    choice = input("Mời bạn nhập lựa chọn (1-8): ")

    if choice == "1":
        display_player(football_players)

    elif choice == "2":
        add_player(football_players)

    elif choice == "3":
        update_player(football_players)

    elif choice == "4":
        delete_player(football_players)

    elif choice == "8":
        print("Đã thoát chương trình!")
        break

    else:
        print("Mời bạn nhập lựa chọn hợp lệ từ 1 đến 8!")