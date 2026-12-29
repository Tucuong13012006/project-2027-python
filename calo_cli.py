import json
import os
ten = 'Cường'
def tinh_tong_calo(ds):
    total = 0
    for item in ds:
        total = total + item["calo"]
    return total   
FILE_DATA = "calo_data.json"
if os.path.exists(FILE_DATA):
    with open(FILE_DATA, "r", encoding="utf-8") as f:
        danh_sach = json.load(f)
else:
    danh_sach = []
while True:
    mon = input("Món bạn vừa ăn ( gõ 'xong' để dừng): ").strip()
    if mon.lower() == "xong":
        break
    while True:
        try:
            calo = int(input("Bao nhiêu calo? "))
            if calo <= 0:
                print("Số calo phải lớn hơn 0! Nhập lại nhé!")
                continue
            break
        except ValueError:
            print("Lỗi: Calo phải là số nguyên! Nhập lại nhé")
            continue

    bua_an = {"mon": mon, "calo": calo}
    danh_sach.append(bua_an)
with open(FILE_DATA, "w", encoding="utf-8") as f:
    json.dump(danh_sach, f, ensure_ascii=False, indent=2)
print("Danh sách món ăn:", danh_sach)
tong = tinh_tong_calo(danh_sach)
print(f"Tổng calo {ten} ăn ngày hôm nay là: {tong} kcal")
if tong <= 1850:
    print(f"Bạn đã đạt thâm hụt kcal và còn dư {1850 - tong} kcal")
else:
    print(f"Bạn đã vượt {tong - 1850} kcal so với mục tiêu")
