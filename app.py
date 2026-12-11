import streamlit as st

st.title("NotaAI")
st.write("Your study assistant for lecture PDFs.")

uploaded_file = st.file_uploader("Upload your lecture PDF", type="pdf")

if uploaded_file is not None:
    st.success(f"Loaded: {uploaded_file.name}")

if "chat_history" not in st.session_state:
    st.session_state.messages = []

for one_message in st.session_state.messages:
    with st.chat_message(one_message["role"]):
        st.write(one_message["content"])

new_question = st.chat_input("Ask a question about your notes")

if new_question:
    st.session_state.chat_history.append({"role": "user", "content": new_question})
    with st.chat_message("user"):
        st.write(new_question)

    reply = "The AI is not connected yet."
    st.session_state.chat_history.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)     