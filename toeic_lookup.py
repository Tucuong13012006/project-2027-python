import json
import os
import requests
FILE_DATA = "my_toeic_vocab.json"
if os.path.exists(FILE_DATA):
    with open(FILE_DATA, "r", encoding="utf-8") as f:
        vocab_list = json.load(f)
else:
    vocab_list = []
while True:
    tu = input("Nhập từ tiếng Anh cần tra (nhấn xong để kết thúc): ").strip().lower()
    if tu == "xong":
        break
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{tu}"
    try:
        res = requests.get(url, timeout=5)
    except requests.RequestException:
        print("Vui lòng kiểm tra lại kết nối mạng")
        continue
    if res.status_code == 200:
        api_data =res.json()
        tu_vung = api_data[0]["word"]
        phien_am = api_data[0].get("phonetic")
        meaning = api_data[0]["meanings"][0]
        loai_tu = meaning["partOfSpeech"]
        dinh_nghia = meaning["definitions"][0]["definition"]
        vi_du = meaning["definitions"][0].get("example")
        print(tu_vung, phien_am, loai_tu, dinh_nghia, vi_du)
    else:
        print("Không tìm thấy từ này")
        continue
    vocab = {
        "word": tu_vung,
        "phonetic": phien_am,
        "partOfSpeech": loai_tu,
        "definition": dinh_nghia,
        "example": vi_du,
    }
    da_co=False
    for i in vocab_list:
        if (vocab["word"] == i["word"]):
            da_co=True
            print("Từ này đã có trong danh sách")
            break
    if not da_co:
        vocab_list.append(vocab) 
        with open(FILE_DATA, "w", encoding="utf-8") as f:
            json.dump(vocab_list, f, ensure_ascii=False, indent=2)
    else:
        continue
