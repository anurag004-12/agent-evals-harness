import os

def get_api_key():
    # 1. Environment variable (laptop or .env users)
    key = os.getenv("GEMINI_API_KEY")
    if key:
        return key
    # 2. Streamlit Cloud secrets
    try:
        import streamlit as st
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass
    # 3. Colab secrets
    try:
        from google.colab import userdata
        return userdata.get("GEMINI_API_KEY")
    except Exception:
        pass
    raise RuntimeError("GEMINI_API_KEY not found. See README setup.")
