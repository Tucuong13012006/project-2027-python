ten = 'Cường'
def tinh_tong_calo(ds):
    total = 0
    for item in ds:
        total = total + item["calo"]
    return total   
danh_sach = []
while True:
    mon = input("Món bạn vừa ăn ( gõ 'xong' để dừng): ")
    if mon == "xong":
        break
    calo = int(input("Bao nhiêu calo? "))
    bua_an = {"mon": mon, "calo": calo}
    danh_sach.append(bua_an)
print("Danh sách món ăn:", danh_sach)
tong = tinh_tong_calo(danh_sach)
print(f"Tổng calo {ten} ăn ngày hôm nay là: {tong} kcal")
if tong <= 1850:
    print(f"Bạn đã đạt thâm hụt kcal và còn dư {1850 - tong} kcal")
else:
    print(f"Bạn đã vượt {tong - 1850} kcal so với mục tiêu")
