from langchain_huggingface import HuggingFaceEmbeddings

class EmbeddingGenerator:

    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.embedding_model = HuggingFaceEmbeddings(
            model_name=model_name
        )

    def generate_embeddings(self, chunks):
        return self.embedding_model, chunks