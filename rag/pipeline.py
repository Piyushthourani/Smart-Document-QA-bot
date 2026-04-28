from rag.components import (
    load_pdf,
    split_documents,
    get_embeddings,
    create_vectorstore,
    get_retriever,
    get_llm,
    format_context
)


# 🔹 Build pipeline (run once)
def build_pipeline(file_path):
    documents = load_pdf(file_path)
    docs = split_documents(documents)
    docs = [doc for doc in docs if doc.page_content and doc.page_content.strip()]

    if not docs:
        raise ValueError("No text found in the PDF. Please upload a text-based PDF.")

    embeddings = get_embeddings()
    vectorstore = create_vectorstore(docs, embeddings)

    retriever = get_retriever(vectorstore)
    return retriever


# 🔹 Generate answer
def generate_answer(query, retriever):
    llm = get_llm()

    docs = retriever.invoke(query)
    context = format_context(docs)

    prompt = f"""
You are a helpful assistant. Answer ONLY from the given context.
If the answer is not present, say "Not found in document".

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content, docs