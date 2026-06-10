
# Dữ liệu mẫu ban đầu
blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


# ====================== HELPER FUNCTIONS ======================

def find_bag_index(inventory: list, bag_code: str) -> int:
    """Tìm vị trí túi máu theo mã, trả về -1 nếu không tìm thấy"""
    code = bag_code.strip().upper()
    if not code:
        return -1
    for i, bag in enumerate(inventory):
        if bag.startswith(code + "-"):
            return i
    return -1


def normalize_name(name: str) -> str:
    """Chuẩn hóa tên người hiến"""
    return name.strip().title()


def normalize_blood_type(btype: str) -> str:
    """Chuẩn hóa nhóm máu (ví dụ: o+ → O+)"""
    return btype.strip().upper().replace(" ", "")


# ====================== CHỨC NĂNG ======================

def display_inventory(inventory: list):
    """Chức năng 1: Xem danh sách túi máu"""
    print("\n--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("Mã Túi | Người Hiến         | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 70)
    
    total_volume = 0
    for bag in inventory:
        parts = bag.split("-")
        if len(parts) == 5:
            code, name, btype, volume, expiry = parts
            print(f"{code:<6} | {name:<18} | {btype:<8} | {volume:>6} ml  | {expiry}")
            total_volume += int(volume)
    
    print("-" * 70)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory: list):
    """Chức năng 2: Nhập túi máu mới"""
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    ma_tui = input("Nhập mã túi máu mới: ").strip().upper()
    if not ma_tui:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    if find_bag_index(inventory, ma_tui) != -1:
        print(f"Lỗi: Mã túi máu {ma_tui} đã tồn tại! Vui lòng nhập mã khác.")
        return
    
    ten_hien = input("Nhập tên người hiến: ").strip()
    if not ten_hien:
        print("Lỗi: Tên người hiến không được để trống!")
        return
    ten_hien = normalize_name(ten_hien)
    
    nhom_mau = input("Nhập nhóm máu: ").strip()
    nhom_mau = normalize_blood_type(nhom_mau)
    
    # Nhập thể tích
    while True:
        the_tich = input("Nhập thể tích (ml): ").strip()
        if the_tich.isdigit() and int(the_tich) > 0:
            the_tich = int(the_tich)
            break
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
    
    ngay_het_han = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    
    # Ghép chuỗi và thêm vào kho
    new_bag = f"{ma_tui}-{ten_hien}-{nhom_mau}-{the_tich}-{ngay_het_han}"
    inventory.append(new_bag)
    print(f"\nThành công: Đã nhập túi máu {ma_tui} vào kho!")
    print(f"Dữ liệu được lưu: {new_bag}")


def update_expiry(inventory: list):
    """Chức năng 3: Gia hạn / Sửa ngày hết hạn"""
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    
    ma_tui = input("Nhập mã túi máu cần cập nhật: ").strip()
    if not ma_tui:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    
    index = find_bag_index(inventory, ma_tui)
    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {ma_tui.upper()} trong kho!")
        return
    
    # Tách chuỗi để sửa
    parts = inventory[index].split("-")
    print(f"Đang cập nhật cho túi máu: {parts[0]} - {parts[1]}")
    
    ngay_moi = input("Nhập ngày hết hạn mới (DD/MM/YYYY): ").strip()
    if not ngay_moi:
        print("Lỗi: Ngày hết hạn không được để trống!")
        return
    
    parts[4] = ngay_moi
    inventory[index] = "-".join(parts)
    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {parts[0]}!")


def remove_blood_bag(inventory: list):
    """Chức năng 4: Xuất / Hủy túi máu"""
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    
    ma_tui = input("Nhập mã túi máu cần xuất/hủy: ").strip()
    if not ma_tui:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    
    index = find_bag_index(inventory, ma_tui)
    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {ma_tui.upper()} trong kho!")
        return
    
    parts = inventory[index].split("-")
    print(f"Thành công: Đã xuất túi máu {parts[0]} ({parts[1]}) khỏi kho!")
    inventory.pop(index)


# ====================== MENU CHÍNH ======================
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()
