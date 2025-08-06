import streamlit as st
import requests

st.set_page_config(
    page_title="🧪 Physics Chat Agent",
    page_icon="💬",
    layout='wide',
    initial_sidebar_state="collapsed"
)

st.markdown(
    "<h1 style='text-align: center; font-size: 100px; color: white;'>Physics Calculator Chat Agent</h1>",
    unsafe_allow_html=True
)
st.markdown("---")


# URL of the FastAPI backend
API_URL = "http://localhost:8000"  # Use the appropriate URL for your setup

# Initialize chat history
if 'chat_history' not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(msg['content'])

# User input for the chat
st.markdown("""
    <style>
    .big-textarea textarea {
        font-size: 40px !important;
        padding: 1rem !important;
        height: 250px !important;
        width: 100% !important;
        border-radius: 100px !important;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    textarea {
        font-size: 50px !important;
        line-height: 1.6 !important;
        padding: 1rem !important;
        border-radius: 100px !important;
    }
    </style>
""", unsafe_allow_html=True)


user_input = st.text_area(
    label="✍️ Введи запит:",
    key="custom_input",
    placeholder="Напиши щось про фізику...",
    height=200,
    label_visibility="collapsed"
)

st.markdown("""
    <style>
    div.stButton > button {
        font-size: 60px !important;
        padding: 1.6rem 3.4rem !important; 
        border-radius: 12px;
        background-color: #262730;
        color: white;
        border: 1px solid #999;
        margin-top: 10px;
        margin-bottom: 50px;
        align-self: flex-end;
        height: 80px;
    }

    div.stButton > button p {
        font-size: 60px !important;
        font-weight: bold;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

submit = st.button("📤 Надіслати", use_container_width=True)

if submit and user_input:
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(f"<div style='font-size: 60px;'>{user_input}</div>", unsafe_allow_html=True)
    # Send the user input to the FastAPI backend
    try:
        response = requests.post(f"{API_URL}/query", json={"question": user_input})
        result = response.json()["answer"]
    except Exception as e:
        result = f"Error: {str(e)}"
    # Display the response from the agent
    st.session_state.messages.append({"role": "assistant", "content": result})
    with st.chat_message("assistant"):
        st.markdown(f"<div style='font-size: 60px;'>{result}</div>", unsafe_allow_html=True)



