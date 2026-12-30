import requests
tu = input("Nhập từ tiếng Anh cần tra: ").strip().lower()
url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{tu}"
res = requests.get(url)
if res.status_code == 200:
    data =res.json()
    tu_vung = data[0]["word"]
    phien_am = data[0].get("phonetic", "Không có phiên âm")
    print(f"Từ: {tu_vung} | Phiên âm: {phien_am}")
    meaning = data[0]["meanings"][0]
    loai_tu = meaning["partOfSpeech"]
    dinh_nghia = meaning["definitions"][0]["definition"]
    vi_du = meaning["definitions"][0].get("example", "Chưa có ví dụ")
    print(f"Loại từ: {loai_tu}")
    print(f"Định nghĩa: {dinh_nghia}")
    print(f"Ví dụ: {vi_du}")
else:
    print("Không tìm thấy từ này")
