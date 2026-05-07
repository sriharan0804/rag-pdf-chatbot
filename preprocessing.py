from langchain_text_splitters import RecursiveCharacterTextSplitter

class TextPreprocessor:

    def __init__(self, chunk_size=500, chunk_overlap=100):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def process(self, documents):
        cleaned = []

        for doc in documents:
            text = doc.page_content.replace("\n", " ")
            text = " ".join(text.split())
            doc.page_content = text
            cleaned.append(doc)

        return self.splitter.split_documents(cleaned)