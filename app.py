import os
import tempfile
import warnings

# Suppress transformers deprecation warnings about __path__ access
warnings.filterwarnings("ignore", category=DeprecationWarning, module="transformers")
warnings.filterwarnings("ignore", message=".*Accessing `__path__` from.*")

import streamlit as st

from env import GOOGLE_API_KEY
from rag.pipeline import build_pipeline, generate_answer

st.set_page_config(page_title="Smart Document QA Bot")

st.title("📄 Smart Document QA Bot")


@st.cache_resource
def load_retriever(file_bytes: bytes):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(file_bytes)
        temp_path = tmp.name

    try:
        return build_pipeline(temp_path)
    finally:
        try:
            os.remove(temp_path)
        except OSError:
            pass

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if not GOOGLE_API_KEY:
    st.error("Missing GOOGLE_API_KEY in .env")
    st.stop()

if uploaded_file:
    file_bytes = uploaded_file.getvalue()
    if not file_bytes:
        st.warning("Uploaded file is empty.")
        st.stop()

    try:
        retriever = load_retriever(file_bytes)
    except ValueError as exc:
        st.error(str(exc))
        st.stop()

    query = st.text_input("Ask a question")

    if query:
        with st.spinner("Thinking..."):
            answer, docs = generate_answer(query, retriever)

        st.subheader("Answer")
        st.write(answer)

        with st.expander("Sources"):
            for doc in docs:
                st.write(doc.metadata)