import streamlit as st
import requests
from PIL import Image
import base64
from io import BytesIO

st.title("🚢 Titanic AI Chat Agent")

user_question = st.text_input("Ask me anything about Titanic passengers:")

if st.button("Ask"):
    if user_question.strip() != "":
        response = requests.post("http://127.0.0.1:8000/ask", json={"question": user_question})
        data = response.json()
        
        st.subheader("Answer:")
        st.write(data["answer"])
        
        if data["image"]:
            image_bytes = base64.b64decode(data["image"])
            img = Image.open(BytesIO(image_bytes))
            st.image(img)
