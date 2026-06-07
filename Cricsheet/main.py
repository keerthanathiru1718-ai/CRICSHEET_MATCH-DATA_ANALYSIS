import streamlit as st
import base64
from PIL import Image
from io import BytesIO

def img_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        img_data = img_file.read()
        return base64.b64encode(img_data).decode()
import os

# Get the directory where main.py is located
base_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_dir, "Pages", "BG", "cric dashboard.jpeg")

# Database setup is now handled independently via setup_database.py
# print("Triggering database setup from main.py...", flush=True)
# import setup_database
# setup_database.process_datasets()


try:
    img_base64 = img_to_base64(image_path)

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)), url('data:image/jpeg;base64,{img_base64}');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            padding: 0;
        }}
        .title-container {{
            text-align: center;
            color: white;
            font-size: 4em;
            margin-top: 350px;
            margin-bottom: 20px;
            
        }}
        
        
        </style>
        """, unsafe_allow_html=True
    )

    st.markdown('<div class="title-container">Cricsheet Match Analysis</div>', unsafe_allow_html=True)

except FileNotFoundError:
    st.error("Image not found at the specified path.")
