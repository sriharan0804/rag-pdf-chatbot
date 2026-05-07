from langchain_community.document_loaders import PyPDFLoader
import tempfile
import os

class DocumentIntegration:

    def load_PDF(self, uploaded_file):
        # Convert Streamlit upload → temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            temp_path = tmp_file.name

        try:
            loader = PyPDFLoader(temp_path)
            documents = loader.load()
        finally:
            os.remove(temp_path)

        return documents

    def validate_document(self, documents):
        if not documents:
            raise ValueError("Empty PDF")

        total = sum(len(doc.page_content) for doc in documents)

        if total < 50:
            raise ValueError("Too small PDF content")

        return True