#  RAG PDF Chatbot using LangChain, FAISS & HuggingFace

An end-to-end Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask questions based on the document content.  
The system retrieves relevant context from the PDF and generates accurate answers using a local HuggingFace language model.

---

#  Features

-  PDF Upload & Processing
-  Text Cleaning & Chunking
-  Embedding Generation using MiniLM
-  Semantic Search using FAISS
-  Local LLM Response Generation
-  Streamlit Chat Interface
-  Source Page Retrieval
-  Fully Local Pipeline (No Paid API Required)

---

#  System Architecture

```text
PDF Upload
     ↓
Document Loader
     ↓
Text Preprocessing
     ↓
Chunking
     ↓
Embedding Generation
     ↓
FAISS Vector Database
     ↓
Query Processing
     ↓
Retriever
     ↓
Prompt Augmentation
     ↓
LLM Response Generation
     ↓
Final Answer + Sources
