so_gio = float(input("Nhập số giờ làm mỗi tuần: "))
luong_gio = float(input("Nhập thù lao trên mỗi giờ làm tiêu chuẩn: "))
gio_tieu_chuan = 44
gio_vuot_chuan = max(0, so_gio - gio_tieu_chuan)
thuc_linh = min(so_gio, gio_tieu_chuan) * luong_gio + gio_vuot_chuan * luong_gio * 1.5
print("Số tiền thực lĩnh của nhân viên:", thuc_linh)
