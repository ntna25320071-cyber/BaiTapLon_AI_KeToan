import math

# 1. Hàm tính giai thừa
def tinh_giai_thua(n):
    if n < 0:
        return "Không tính được giai thừa cho số âm"
    return math.factorial(n)

# 2. Hàm tính giá trị trung bình của dãy số
def tinh_trung_binh(danh_sach_so):
    if not danh_sach_so:
        return 0
    return sum(danh_sach_so) / len(danh_sach_so)

# 3. Hàm tính lãi kép sau 12 tháng
def tinh_loi_nhuan_12_thang(so_tien_ban_dau, lai_suat_nam):
    lai_suat_thang = (lai_suat_nam / 100) / 12
    so_tien_hien_tai = so_tien_ban_dau
    
    for _ in range(12):
        so_tien_hien_tai += so_tien_hien_tai * lai_suat_thang
        
    loi_nhuan_thuan = so_tien_hien_tai - so_tien_ban_dau
    return {
        "tong_tien": round(so_tien_hien_tai, 2),
        "loi_nhuan": round(loi_nhuan_thuan, 2)
    }

if __name__ == "__main__":
    print("=== KẾT QUẢ PHẦN PYTHON CƠ BẢN ===")
    print(f"1. Giai thừa của 5 là: {tinh_giai_thua(5)}")
    
    day_so = [10, 20, 30, 40, 50]
    print(f"2. Trung bình của dãy số {day_so} là: {tinh_trung_binh(day_so)}")
    
    goc = 100000000  # 100 triệu
    lai = 6.5         # 6.5%/năm
    ket_qua_lai = tinh_loi_nhuan_12_thang(goc, lai)
    print(f"3. Gửi {goc:,} VNĐ với lãi suất {lai}%/năm:")
    print(f"   - Tổng tiền nhận được: {ket_qua_lai['tong_tien']:,} VNĐ")
    print(f"   - Lợi nhuận thuần: {ket_qua_lai['loi_nhuan']:,} VNĐ")