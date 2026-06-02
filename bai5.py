student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


def find_student_by_id(records, student_id):
    """Tìm học viên theo mã"""

    for student in records:
        if student["student_id"] == student_id:
            return student

    return None


def get_member_status(current_points):
    """Xác định trạng thái thành viên"""

    if current_points < 500:
        return "Cần tích lũy thêm"

    if current_points <= 1500:
        return "Thành viên tiềm năng"

    return "Thành viên ưu tú"


def display_statements(records):
    """Hiển thị sao kê điểm số"""

    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    serial = 1

    for student in records:

        status = get_member_status(
            student["current_points"]
        )

        print(
            f"{serial}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Hiện có: {student['current_points']} | "
            f"Đã tiêu: {student['spent_points']} | "
            f"Hoàn trả: {student['refunded_points']} | "
            f"Hệ số: x{student['multiplier']} | "
            f"Trạng thái: {status}"
        )

        serial += 1

    print("----------------------")


def redeem_rewards(records):
    """Đổi điểm lấy phần thưởng"""

    student_id = input(
        "Nhập mã học viên đổi quà: "
    ).strip().upper()

    student = find_student_by_id(
        records,
        student_id
    )

    if student is None:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:

        try:
            points = int(
                input("Nhập số điểm cần tiêu: ")
            )

            if points <= 0:
                print(
                    "Vui lòng nhập số nguyên dương!"
                )
                continue

            if points > student["current_points"]:
                print(
                    "Số dư điểm không đủ để thực hiện giao dịch!"
                )
                return

            break

        except ValueError:
            print(
                "Vui lòng nhập số nguyên dương!"
            )

    student["current_points"] -= points
    student["spent_points"] += points

    print(
        f"Giao dịch thành công! "
        f"'{student['name']}' đã tiêu {points} điểm. "
        f"Số dư còn lại: {student['current_points']} điểm."
    )


def appeal_score(records):
    """Phúc khảo bài thi"""

    student_id = input(
        "Nhập mã học viên cần phúc khảo: "
    ).strip().upper()

    student = find_student_by_id(
        records,
        student_id
    )

    if student is None:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:

        try:
            points = int(
                input("Nhập số điểm hoàn lại: ")
            )

            if points <= 0:
                print(
                    "Vui lòng nhập số nguyên dương!"
                )
                continue

            if points > student["spent_points"]:
                print(
                    "Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!"
                )
                return

            break

        except ValueError:
            print(
                "Vui lòng nhập số nguyên dương!"
            )

    student["spent_points"] -= points
    student["current_points"] += points
    student["refunded_points"] += points

    print(
        f"Hoàn điểm thành công! "
        f"'{student['name']}' được cộng lại {points} điểm."
    )


def activate_multiplier(records):
    """Kích hoạt hệ số nhân"""

    student_id = input(
        "Nhập mã học viên nhận hệ số: "
    ).strip().upper()

    student = find_student_by_id(
        records,
        student_id
    )

    if student is None:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:

        try:
            multiplier = float(
                input(
                    "Nhập hệ số nhân mới (1.0 - 3.0): "
                )
            )

            if 1.0 <= multiplier <= 3.0:
                break

            print(
                "Hệ số nhân không hợp lệ. "
                "Chỉ chấp nhận số từ 1.0 đến 3.0"
            )

        except ValueError:
            print(
                "Hệ số nhân không hợp lệ. "
                "Chỉ chấp nhận số từ 1.0 đến 3.0"
            )

    student["multiplier"] = multiplier

    print(
        f"Đã kích hoạt hệ số x{multiplier} "
        f"cho học viên '{student['name']}'."
    )


def grade_assignment(records):
    """Chấm bài và cộng điểm"""

    student_id = input(
        "Nhập mã học viên vừa nộp bài: "
    ).strip().upper()

    student = find_student_by_id(
        records,
        student_id
    )

    if student is None:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:

        try:
            base_points = int(
                input(
                    "Nhập số điểm gốc đạt được: "
                )
            )

            if base_points <= 0:
                print(
                    "Vui lòng nhập số nguyên dương!"
                )
                continue

            break

        except ValueError:
            print(
                "Vui lòng nhập số nguyên dương!"
            )

    actual_points = int(
        base_points *
        student["multiplier"]
    )

    student["current_points"] += actual_points

    print(
        f"Hệ số hiện tại của "
        f"'{student['name']}' là "
        f"x{student['multiplier']}."
    )

    print(
        f"Điểm thực nhận: {actual_points}."
    )

    print(
        f"Đã cộng {actual_points} điểm "
        f"vào tài khoản!"
    )


def display_menu():
    """Hiển thị menu"""

    print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
    print("1. Hiển thị sao kê điểm số")
    print("2. Đổi điểm lấy phần thưởng")
    print("3. Phúc khảo bài thi (Hoàn điểm)")
    print("4. Kích hoạt (Hệ số nhân điểm)")
    print("5. Chấm bài (thêm điểm)")
    print("6. Thoát chương trình")
    print("=====================================================")


def main():
    """Chương trình chính"""

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        if choice == "1":
            display_statements(student_records)

        elif choice == "2":
            redeem_rewards(student_records)

        elif choice == "3":
            appeal_score(student_records)

        elif choice == "4":
            activate_multiplier(student_records)

        elif choice == "5":
            grade_assignment(student_records)

        elif choice == "6":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )

main()