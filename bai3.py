for employee_number in range(1,4):
    emp_id = input('Nhập mã nhân viên: ');
    full_name = input('Nhập họ và tên nhân viên: ');
    department = input('Nhập phòng ban: ');

    if emp_id.strip() == "" or full_name.strip() == '':
        print('Cảnh báo: Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này')
    else:
        print('\n---PHIẾU HỒ SƠ ĐIỆN TỬ---');
        print('Mã nhân viên:', emp_id);
        print('Họ và tên nhân viên:', full_name);
        print('Phòng ban công tác:', department);
        print('\n');