import os
import streamlit as st

# Bac cau: copy key tu Streamlit Secrets sang bien moi truong
# TRUOC khi import agent (vi agent.py tao Anthropic() luc import).
try:
    os.environ["ANTHROPIC_API_KEY"] = st.secrets["ANTHROPIC_API_KEY"]
except Exception:
    pass

from agent import run_agent

st.title("Trợ Lý Email AI")

if "history" not in st.session_state:
    st.session_state.history = []

for vai_tro, noi_dung in st.session_state.history :
    st.chat_message(vai_tro).write(noi_dung)
    
question = st.chat_input("Hỏi trợ lý email...")

if question:
    st.session_state.history.append(("user",question))
    st.chat_message("user").write(question)
    with st.spinner("Đang xử lý"):
        answer = run_agent(question)
    st.session_state.history.append(("assistant",answer))
    st.chat_message("assistant").write(answer)
    