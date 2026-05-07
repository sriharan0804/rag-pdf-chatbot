from langchain_community.vectorstores import FAISS
import os

class VectorStoreManager:

    def __init__(self, save_path="vector_db"):
        self.save_path = save_path
        self.db = None

    def create_vector_store(self, chunks, embedding_model):
        self.db = FAISS.from_documents(chunks, embedding_model)
        return self.db

    def save(self):
        self.db.save_local(self.save_path)

    def load(self, embedding_model):
        self.db = FAISS.load_local(self.save_path, embedding_model)
        return self.db

    def search(self, query, k=3):
        return self.db.similarity_search(query, k=k)