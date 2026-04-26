import streamlit as st
from pdf_loader import extract_text_from_pdf
from rag import chunk_text, get_embeddings, store_embeddings, search, build_context, get_answer
st.set_page_config(page_title="DocuRAG AI", layout="wide")

st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: white;
    }
    .stChatMessage {
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("DocuRAG AI")
st.caption(" Upload a PDF and chat with it")
if "processed" not in st.session_state:
    st.session_state.processed = False

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "embeddings" not in st.session_state:
    st.session_state.embeddings = []

if "chat" not in st.session_state:
    st.session_state.chat = []
with st.sidebar:
    st.header("📂 Upload PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

    if uploaded_file and not st.session_state.processed:
        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.read())

        st.info("⏳ Processing PDF...")

        text = extract_text_from_pdf("temp.pdf")
        chunks = chunk_text(text)
        embeddings = get_embeddings(chunks)

        # Save in session
        st.session_state.chunks = chunks
        st.session_state.embeddings = embeddings
        st.session_state.processed = True

        st.success("PDF ready!!!! Start asking questions.")

    if st.button("Reset"):
        st.session_state.processed = False
        st.session_state.chunks = []
        st.session_state.embeddings = []
        st.session_state.chat = []
        st.success("Reset done!")
if st.session_state.processed:

    store_embeddings(st.session_state.embeddings, st.session_state.chunks)
    user_input = st.chat_input("💬 Ask something from your PDF...")

    if user_input:
        st.session_state.chat.append(("user", user_input))

        with st.spinner("🤖 Thinking..."):
            query_embedding = get_embeddings([user_input])[0]
            top_chunks = search(query_embedding)

            if not top_chunks:
                answer = "❌ No relevant content found in the document."
            else:
                context = build_context(top_chunks)
                answer = get_answer(user_input, context)

        st.session_state.chat.append(("assistant", answer))
        st.session_state.last_sources = top_chunks
    for role, msg in st.session_state.chat:
        if role == "user":
            with st.chat_message("user"):
                st.write(f"🧑‍💻 {msg}")
        else:
            with st.chat_message("assistant"):
                st.write(f"🤖 {msg}")

    if "last_sources" in st.session_state:
        with st.expander("📌 View Source Context"):
            for i, chunk in enumerate(st.session_state.last_sources):
                st.write(f"**Chunk {i+1}:** {chunk[:300]}...")

else:
    st.info("👈 Upload a PDF from the sidebar to begin.")