danh_sach_ve = [{
    'id': 'TK001',
    'su_co': 'Khong dang nhap duoc App',
    'ten': 'Nguyen Van A',
    'tg_cam_ket': 30,
    'tg_thuc_te': 45,
    'tg_chenh_lech': 15,
    'vi_pham': 'Cảnh báo'
}]

def hien_thi(list_ticket):
    if not list_ticket:
        print("Danh sách hiện đang trống")
        return
    print("ID    | Sự cố                          | Tên             | Thời gian cam kết | Thời gian thực tế | Thời gian chênh lệch | Vi phạm")
    for value in list_ticket:
        print(f"{value['id']} | {value['su_co']:<30} | {value['ten']:<15} | {value['tg_cam_ket']:<17} | {value['tg_thuc_te']:<17} | {value['tg_chenh_lech']:<20} | {value['vi_pham']}")

def check_int(do):
    while True:
        tg = input(f"Hãy nhập thời gian {do}: ").strip()
        if not tg.isdigit():
            print("Hãy nhập số tự nhiên")
            continue
        tg = int(tg)
        if tg == 0:
            print("Hãy nhập thời gian lớn hơn 0")
            continue
        return tg

def phan_loai(a, b):
    thoi_gian_chenh_lech = b - a
    if thoi_gian_chenh_lech < 0:
        return thoi_gian_chenh_lech, "hoàn hảo"
    elif thoi_gian_chenh_lech == 0:
        return thoi_gian_chenh_lech, "đạt chuẩn"
    elif thoi_gian_chenh_lech < 20:
        return thoi_gian_chenh_lech, "cảnh báo"
    elif thoi_gian_chenh_lech >= 20:
        return thoi_gian_chenh_lech, "nghiêm trọng" 

def check_name(text, do):
    while True:
        new_name = input(f"Hãy nhập {text} khách hàng muốn {do}: ").strip().title()
        if not new_name:
            print("Tên khách hàng không được để trống")
            continue
        return new_name

def check_id(do):
    while True:
        new_id = input(f"Hãy nhập mã bạn muốn {do}: ").strip().upper()
        if not new_id:
            print("Mã không được để trống")
            continue
        break
    for value in danh_sach_ve:
        if value['id'] == new_id:
            return value, new_id
    return {}, new_id

def them():
    new_ticket, new_id = check_id("tiếp nhận")
    if new_ticket:
        print("Đã tồn tại mã này trong hệ thống")
        return
    new_ticket['id'] = new_id
    new_ticket['su_co'] = check_name("sự cố", "tiếp nhận")
    new_ticket['ten'] = check_name("tên", "tiếp nhận")
    new_ticket['tg_cam_ket'] = check_int("cam kết")
    new_ticket['tg_thuc_te'] = check_int("thực tế")
    new_ticket['tg_chenh_lech'], new_ticket['vi_pham'] = phan_loai(new_ticket['tg_cam_ket'], new_ticket['tg_thuc_te'])
    danh_sach_ve.append(new_ticket)
    print("Thêm thành công")

def cap_nhat():
    ticket, input_id = check_id("cập nhật")
    if not ticket:
        print(f"Không tồn tại mã {input_id} trong hệ thống")
        return
    ticket['su_co'] = check_name("sự cố", "tiếp nhận")
    ticket['tg_cam_ket'] = check_int("cam kết")
    ticket['tg_thuc_te'] = check_int("thực tế")
    ticket['tg_chenh_lech'], ticket['vi_pham'] = phan_loai(ticket['tg_cam_ket'], ticket['tg_thuc_te'])
    print("Cập nhật thành công")

def xoa():
    ticket, input_id = check_id("xóa")
    if not ticket:
        print(f"Không tồn tại mã {input_id} trong hệ thống")
        return
    
    choose = input("Bạn có chắc muốn xóa vé hỗ trợ này không? (Y/N)").strip().upper()
    if choose == "Y":
        danh_sach_ve.remove(ticket)
        print("Xóa thành công")
        return
    else:
        print("Xóa thất bại")
        return
    
def thong_ke():
    hoan_hao = 0
    dat_chuan = 0
    canh_bao = 0 
    nghiem_trong = 0
    for value in danh_sach_ve:
        if value['tg_chenh_lech'] < 0:
            hoan_hao += 1
        elif value['tg_chenh_lech'] == 0:
            dat_chuan += 1
        elif value['tg_chenh_lech'] < 20:
            canh_bao += 1
        elif value['tg_chenh_lech'] >= 20:
            nghiem_trong += 1
    print(f"Số trường hợp hoàn hảo: {hoan_hao}")
    print(f"Số trường hợp đạt chuẩn: {dat_chuan}")
    print(f"Số trường hợp cảnh báo: {canh_bao}")
    print(f"Số trường hợp nghiêm trọng: {nghiem_trong}")

def tim_kiem():
    while True:
        input_choose = input('''
                    Bạn muốn tìm kiếm theo phương thức nào:
                    1. Tìm kiếm theo mã 
                    2. Tìm kiếm theo tên
                    Hãy nhập lựa chọn của bạn: ''').strip()
        if input_choose == "1":
            ticket, input_id = check_id("xóa")
            if not ticket:
                print(f"Không tồn tại mã {input_id} trong hệ thống")
                return
            hien_thi([ticket])
            return
        elif input_choose == "2":
            find_name = check_name("tên", "tìm kiếm")
            find_list = []
            for value in danh_sach_ve:
                if find_name in value['ten']:
                    find_list.append(value)
            if not find_list:
                print("Không tồn tại tên muốn tìm kiếm trong hệ thống")
                return
            hien_thi(find_list)
            return
        else:
            print("Dữ liệu không hợp lệ")

def menu():
    return input('''
        --- MENU ---
        1. Hiển thị danh sách ticket
        2. Tiếp nhận ticket mới
        3. Cập nhật tiến độ xử lý
        4. Xóa ticket khỏi hệ thống
        5. Tìm kiếm yêu cầu hỗ trợ
        6. Thống kê chất lượng dịch vụ
        7. Thoát chương trình
        
        Hãy nhập lựa chọn của bạn: ''').strip()

def main():
    while True:
        choice = menu()
        match choice:
            case "1":
                hien_thi(danh_sach_ve)
            case "2":
                them()
            case "3":
                cap_nhat()
            case "4":
                xoa()
            case "5":
                tim_kiem()
            case "6":
                thong_ke()
            case "7":
                print("Kết thúc chương trình")
                break
            case _:
                print("Dữ liệu không hợp lệ")

main()