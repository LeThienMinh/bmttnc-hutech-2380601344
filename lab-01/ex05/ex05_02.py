import re

def tinh_tong(chuoi):
    # "-" đứng ngay trước chữ số thì là số âm, ví dụ "-20"
    cac_so = [int(x) for x in re.findall(r'-?\d+', chuoi)]
    tong_duong = sum(x for x in cac_so if x > 0)
    tong_am = sum(x for x in cac_so if x < 0)
    return tong_duong, tong_am

chuoi = input("Nhập chuỗi: ")
duong, am = tinh_tong(chuoi)
print("Giá trị dương:", duong)
print("Giá trị âm:", am)
