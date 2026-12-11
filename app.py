import streamlit as st

st.set_page_config(page_title="NotaAI", page_icon="📚")


def format_file_size(size_in_bytes):
    size_in_kb = size_in_bytes / 1024
    if size_in_kb < 1024:
        return f"{size_in_kb:.1f} KB"
    size_in_mb = size_in_kb / 1024
    return f"{size_in_mb:.1f} MB"


st.title("NotaAI")
st.caption("Your study assistant for lecture PDFs.")

with st.sidebar:
    st.header("Your notes")
    pdf_file = st.file_uploader("Upload your lecture PDF", type="pdf")
    if pdf_file is not None:
        st.success("PDF loaded")
        st.write(f"Name: {pdf_file.name}")
        st.write(f"Size: {format_file_size(pdf_file.size)}")

if pdf_file is None:
    st.info("Upload a PDF in the sidebar to begin.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for one_message in st.session_state.chat_history:
    with st.chat_message(one_message["role"]):
        st.write(one_message["content"])

new_question = st.chat_input("Ask a question about your notes")

if new_question:
    st.session_state.chat_history.append({"role": "user", "content": new_question})
    with st.chat_message("user"):
        st.write(new_question)

    if pdf_file is None:
        ai_reply = "Please upload a PDF in the sidebar first."
    else:
        ai_reply = "The AI is not connected yet."
    st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})
    with st.chat_message("assistant"):
        st.write(ai_reply)