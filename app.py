import streamlit as st

st.title("NotaAI")
st.write("Your study assistant for lecture PDFs.")

uploaded_file = st.file_uploader("Upload your lecture PDF", type="pdf")

if uploaded_file is not None:
    st.success(f"Loaded: {uploaded_file.name}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question about your notes")

if question:
    st.session_state.message.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    reply = "The AI is not connected yet."
    st.session_state.message.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)     