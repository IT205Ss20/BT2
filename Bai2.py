# ==========================================
# VẬN DỤNG CƠ BẢN - LỖI HỆ THỐNG TÍNH THƯỞNG RP
# ==========================================

# (1) PHÂN TÍCH LỖI (CODE REVIEW)

"""
Câu 1:
Lỗi:

    IndexError: tuple index out of range

xuất hiện tại dòng:

    r = p[2]

Đối với Levi:

    ("Levi", 120, 2500)

Tuple có 3 phần tử:

    p[0] = "Levi"
    p[1] = 120
    p[2] = 2500

nên truy cập p[2] hoàn toàn hợp lệ.

Đối với SofM:

    ("SofM", 150)

Tuple chỉ có 2 phần tử:

    p[0] = "SofM"
    p[1] = 150

Khi chương trình truy cập:

    p[2]

thì phần tử này không tồn tại nên Python phát sinh:

    IndexError: tuple index out of range

và chương trình bị dừng ngay lập tức.


Câu 2:
Giả sử sửa dữ liệu của SofM thành:

    ("SofM", 150, 2800)

thì chương trình sẽ chạy tiếp đến Optimus:

    ("Optimus", 100, "N/A")

Khi thực hiện:

    int("N/A")

Python không thể chuyển chuỗi "N/A" thành số nguyên.

Chương trình sẽ sập tại dòng:

    b = (m * 10) + (int(r) * 0.5)

và xuất hiện lỗi:

    ValueError

với thông báo tương tự:

    ValueError: invalid literal for int() with base 10: 'N/A'


Câu 3:
Nếu thêm dòng:

    print("Đang xử lý:", p)

ngay sau:

    for p in ds:

thì trước khi xử lý từng tuyển thủ chương trình sẽ hiển thị dữ liệu hiện tại.

Ví dụ:

    Đang xử lý: ('Levi', 120, 2500)
    Đang xử lý: ('SofM', 150)

Nhờ đó có thể nhanh chóng xác định chương trình bị lỗi ở tuyển thủ nào và dữ liệu nào đang gây ra lỗi.


Câu 4:
Các tên biến cũ:

    ds, p, t, m, r, b

không thể hiện rõ ý nghĩa.

Theo chuẩn Clean Code nên đổi thành:

    ds -> player_records
    p  -> record
    t  -> name
    m  -> matches
    r  -> mmr
    b  -> bonus

Code sẽ dễ đọc và dễ bảo trì hơn.
"""

# ==========================================
# (2) REFACTORING + EXCEPTION HANDLING
# ==========================================

# Dữ liệu từ API
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    """
    Tính thưởng RP theo công thức:
    Bonus = (matches * 10) + (mmr * 0.5)
    """
    return (matches * 10) + (mmr * 0.5)


def process_bonus(records):
    """
    Duyệt danh sách tuyển thủ và tính thưởng.
    Có xử lý ngoại lệ để chương trình không bị sập.
    """

    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in records:

        try:
            name = record[0]
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)

            print(
                f"Tuyển thủ {name} nhận được {bonus} RP"
            )

        except IndexError:
            name = record[0]
            print(
                f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!"
            )
            continue

        except ValueError:
            name = record[0]
            print(
                f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!"
            )
            continue

    print("--- HOÀN TẤT ---")


# Chạy chương trình
process_bonus(player_records)