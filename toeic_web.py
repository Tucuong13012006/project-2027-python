import json
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

st.title("Từ điển TOEIC")
tu = st.text_input("Nhập từ cần tra: ")
if st.button("Tra từ"):
    if not tu.strip():
        st.warning("Vui lòng nhập lại")
    else: 
        try:
            with st.spinner("Loading"):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=f"""Giải thích từ '{tu}' có trong bài thi TOEIC. 
                        Trả về JSON 4 key.
                        - nghia_vn: nghĩa tiếng Việt
                        - vi_du: ví dụ trong TOEIC
                        - paraphrase: các từ đồng nghĩa thường gặp trong TOEIC
                        - meo_nho: cách nhớ từ 
                        """,
                    config=types.GenerateContentConfig(response_mime_type="application/json")
                )
            data = json.loads(response.text)
            st.write("**Nghĩa:**",data.get("nghia_vn",""))
            st.write("**Ví dụ:**",data.get("vi_du",""))
            st.write("**Paraphrase:**",data.get("paraphrase",""))
            st.write("**Mẹo nhớ:**",data.get("meo_nho",""))
        except Exception as e:
            st.write(f"error: {e}")