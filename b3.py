raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print("=== DỮ LIỆU GỐC ===")
        print(raw_data)
    elif choice == "2":
        employees = []
        records = raw_data.split("|")
        for record in records:
            fields = [f.strip() for f in record.strip().split(";")]
            if len(fields) != 4:
                continue
            emp_id, name, phone, dept = fields
            emp_id = emp_id.upper()
            name = " ".join([w.capitalize() for w in name.split()])
            dept = dept.upper()
            phone = phone.replace("-", "")
            if phone.isdigit():
                phone = "******" + phone[6:]
            else:
                phone = "Invalid Format"
            employees.append([emp_id, name, phone, dept])
        print("=== BÁO CÁO NHÂN SỰ ===")
        print(f"{'ID':<10}{'Họ tên':<20}{'SĐT':<15}{'Phòng ban':<10}")
        print("-"*55)
        for emp in employees:
            print(f"{emp[0]:<10}{emp[1]:<20}{emp[2]:<15}{emp[3]:<10}")

    elif choice == "3":
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        records = raw_data.split("|")
        found = False
        for record in records:
            fields = [f.strip() for f in record.strip().split(";")]
            if len(fields) != 4:
                continue
            emp_id, name, phone, dept = fields
            emp_id = emp_id.upper()
            name = " ".join([w.capitalize() for w in name.split()])
            dept = dept.upper()
            phone = phone.replace("-", "")
            if phone.isdigit():
                phone = "******" + phone[6:]
            else:
                phone = "Invalid Format"
            if emp_id == search_id:
                print("=== THÔNG TIN NHÂN VIÊN ===")
                print(f"ID: {emp_id}")
                print(f"Họ tên: {name}")
                print(f"SĐT: {phone}")
                print(f"Phòng ban: {dept}")
                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")
    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")