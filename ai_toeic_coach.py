import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

while True: 
    tu = input("Nhập từ cần tra (nhấn xong để kết thúc): ").strip().lower()
    if not tu: continue
    if tu == "xong":
        print("Đã kết thúc.")
        break
    try: 
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""Giải thích từ '{tu}' có trong bài thi TOEIC. 
            Trả về JSON 4 key.
            - nghia_vn: nghĩa tiếng Việt
            - vi_du: ví dụ trong TOEIC
            - paraphrase: các từ đồng nghĩa thường gặp trong TOEIC
            - meo_nho: cách nhớ từ 
            """,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        data=json.loads(response.text)
        print("Nghĩa: ", data.get("nghia_vn","Không có"))
        print("Ví dụ: ", data.get("vi_du","Không có"))
        print("Paraphrase: ", data.get("paraphrase","Không có"))
        print("Mẹo nhớ: ", data.get("meo_nho","Không có"))
    except Exception as e:
        print("Lỗi", e)
        continue
    