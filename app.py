import streamlit as st

from integration import DocumentIntegration
from preprocessing import TextPreprocessor
from embedding import EmbeddingGenerator
from vector_store import VectorStoreManager
from query_processing import QueryProcessor
from retriveal import Retriever
from augmentation import AugmentationLayer
from generation import ResponseGenerator
from response import ResponseHandler


# ---------------- UI ----------------
st.set_page_config(page_title="RAG PDF Chatbot", layout="wide")

st.title(" RAG PDF Chatbot (Transformer Paper QA)")
st.write("Upload a PDF and ask questions about it")

# ---------------- SESSION INIT ----------------
if "vector_ready" not in st.session_state:
    st.session_state.vector_ready = False


# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:

    st.info("Processing PDF...")

    # 1. Load PDF
    ingestor = DocumentIntegration()
    documents = ingestor.load_PDF(uploaded_file)

    # 2. Preprocess
    preprocessor = TextPreprocessor()
    chunks = preprocessor.process(documents)

    # 3. Embeddings
    embedder = EmbeddingGenerator()
    embedding_model, chunks = embedder.generate_embeddings(chunks)

    # 4. Vector Store
    vector_store = VectorStoreManager()
    vector_store.create_vector_store(chunks, embedding_model)

    st.session_state.vector_store = vector_store
    st.session_state.vector_ready = True

    st.success("PDF processed successfully ")


# ---------------- QUESTION BOX ----------------
if st.session_state.vector_ready:

    query = st.text_input("Ask a question about the PDF:")

    if query:

        # Pipeline
        qp = QueryProcessor()
        processed_query = qp.process(query)

        retriever = Retriever(st.session_state.vector_store)
        docs = retriever.get_relevant_docs(processed_query, k=3)

        augmentor = AugmentationLayer()
        prompt = augmentor.process(processed_query, docs)

        generator = ResponseGenerator()
        answer = generator.generate(prompt)

        handler = ResponseHandler()
        final_output = handler.build_response(answer, docs)

        # ---------------- OUTPUT ----------------
        st.subheader(" Answer")
        st.write(final_output["answer"])

        st.subheader(" Sources")
        for src in final_output["sources"]:
            st.write(src)