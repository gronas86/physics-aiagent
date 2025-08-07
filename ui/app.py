import os
from dotenv import load_dotenv
import streamlit as st
import requests



load_dotenv()

# 1. Ініціалізація історії чату
if 'messages' not in st.session_state:
    st.session_state.messages = []

# 2. Заголовок сторінки
st.set_page_config(page_title="Physics Chat", page_icon="🧪", layout="wide")
st.markdown(
    "<h1 style='text-align: center; "
    "font-size: 100px;'>Physics Calculator Chat Agent</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

# 3. Виведення історії чату
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(
            f"<div style='font-size: 60px;'>{msg['content']}</div>",
            unsafe_allow_html=True
        )

# 4. Ввід користувача (віджет, який очищає себе автоматично)
st.markdown("""
    <style>
    /* Головне поле введення тексту */
    textarea[data-testid="stChatInputTextArea"] {
        font-size: 55px !important;
        line-height: 1.6 !important;
        padding: 16px !important;
        height: 160px !important;
        min-height: 160px !important;
        max-height: 300px !important;
        color: white !important;
        background-color: #1f1f1f !important;
        border-radius: 12px !important;
        border: 1px solid #555 !important;
        resize: none !important;
    }

    /* Контейнер навколо textarea */
    div[data-baseweb="textarea"] {
        width: 100% !important;
        max-width: 100% !important;
    }

    /* Контейнер усередині ChatInput */
    div[data-testid="stChatInput"] {
        padding: 0 !important;
        margin-top: 20px !important;
    }

    /* Контейнер, який обрізає висоту */
    div[data-testid="stVerticalBlock"] {
        height: auto !important;
        max-height: none !important;
    }

    /* Кнопка надсилання повідомлення */
    button[data-testid="stChatInputSubmitButton"] {
        font-size: 40px !important;
        padding: 14px 24px !important;
        border-radius: 10px !important;
        background-color: #333 !important;
        color: white !important;
        margin-left: 12px !important;
    }
    </style>
""", unsafe_allow_html=True)

user_input = st.chat_input("✍️ Напиши щось про фізику...", key='user_input')

# 5. Обробка відповіді
api_host = os.getenv("FASTAPI_HOST")
backend_port = os.getenv("FASTAPI_PORT", '8000')
steramlit_port = os.getenv("STREAMLIT_PORT", '8503')
api_url = f"http://{api_host}:{backend_port}/"



if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(
            f"<div style='font-size: 60px;'>{user_input}</div>",
            unsafe_allow_html=True
        )

    try:
        response = requests.post(
            f"{api_url}/query", json={"question": user_input})
        result = response.json().get("answer", "Помилка: немає відповіді")
    except Exception as e:
        result = f"❌ Помилка: {str(e)}"

    st.session_state.messages.append({"role": "assistant", "content": result})
    with st.chat_message("assistant"):
        st.markdown(
            f"<div style='font-size: 60px;'>{result}</div>",
            unsafe_allow_html=True
        )
