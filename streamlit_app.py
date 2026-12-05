
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="JARVIS AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #07111f;
    color: #d9f3ff;
}
h1, h2, h3 {
    color: #36cfff !important;
}
.stChatMessage {
    background: #10243a;
    border: 1px solid #174c70;
    border-radius: 12px;
}
section[data-testid="stSidebar"] {
    background: #0b1b2d;
}
.stButton button {
    background: #087eae;
    color: white;
    border: 1px solid #36cfff;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# ◉ J.A.R.V.I.S.")
st.caption("JUST A RATHER VERY INTELLIGENT SYSTEM")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("SYSTEM", "ONLINE")

with col2:
    st.metric("AI CORE", "READY")

with col3:
    st.metric("MODE", "TEXT")

st.markdown("### ◉ PERSONAL AI ASSISTANT")
st.write("Hello! I am JARVIS. How may I assist you today?")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Enter your command...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    reply = (
        "I received your command: " + prompt +
        ". My AI brain is under development."
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)

with st.sidebar:
    st.title("JARVIS CONTROL")
    st.success("System Online")
    st.write("Version: 1.0")
    st.write("Date:", datetime.now().strftime("%d-%m-%Y"))

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Personal AI Project")
    st.caption("Created by You")
