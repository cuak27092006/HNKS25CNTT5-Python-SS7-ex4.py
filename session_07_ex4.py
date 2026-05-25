raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    match choice:
        case "1":
            print("\nDữ liệu gốc:")
            print(raw_data)

        case "2":
            emp_list = raw_data.split("|")

            print(f"{'ID':<10} {'NAME':<20} {'PHONE':<20} {'DEPT':<10}")
            print("-" * 60)

            for emp in emp_list:
                parts = emp.split(";")

                emp_id = parts[0].strip().upper()
                name = parts[1].strip().title()
                phone = parts[2].strip()
                dept = parts[3].strip().upper()

                phone = phone.replace("-", "")

                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                print(f"{emp_id:<10} {name:<20} {phone:<20} {dept:<10}")

        case "3":
            search_id = input("Nhập mã nhân viên: ").strip().upper()
            emp_list = raw_data.split("|")

            found = False

            for emp in emp_list:
                parts = emp.split(";")

                emp_id = parts[0].strip().upper()
                name = parts[1].strip().title()
                phone = parts[2].strip()
                dept = parts[3].strip().upper()

                phone = phone.replace("-", "")

                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                if emp_id == search_id:
                    print("\nTìm thấy:")
                    print(f"ID: {emp_id}")
                    print(f"Tên: {name}")
                    print(f"Phone: {phone}")
                    print(f"Phòng ban: {dept}")
                    found = True
                    break

            if not found:
                print("Không tìm thấy nhân viên")

        case "4":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")