from integration import DocumentIntegration
from preprocessing import TextPreprocessor
from embedding import EmbeddingGenerator
from vector_store import VectorStoreManager
from query_processing import QueryProcessor
from retriveal import Retriever
from augmentation import AugmentationLayer
from generation import ResponseGenerator
from response import ResponseHandler


# ---------------- PDF ----------------
file_path = "1706.03762v7.pdf"

ingestor = DocumentIntegration()
documents = ingestor.load_PDF(file_path)
ingestor.validate_document(documents)


# ---------------- PREPROCESS ----------------
preprocessor = TextPreprocessor()
chunks = preprocessor.process(documents)


# ---------------- EMBEDDINGS ----------------
embedder = EmbeddingGenerator()
embedding_model, chunks = embedder.generate_embeddings(chunks)


# ---------------- VECTOR DB ----------------
vector_store = VectorStoreManager()
vector_store.create_vector_store(chunks, embedding_model)


# ---------------- QUERY ----------------
user_query = input("\nAsk a question: ")

qp = QueryProcessor()
processed_query = qp.process(user_query)


# ---------------- RETRIEVAL ----------------
retriever = Retriever(vector_store)
docs = retriever.get_relevant_docs(processed_query, k=3)


# ---------------- AUGMENTATION ----------------
augmentor = AugmentationLayer()
prompt = augmentor.process(processed_query, docs)


# DEBUG (VERY IMPORTANT)
print("\n🔍 PROMPT:\n", prompt)


# ---------------- GENERATION ----------------
generator = ResponseGenerator()
answer = generator.generate(prompt)


# ---------------- RESPONSE ----------------
handler = ResponseHandler()
final_output = handler.build_response(answer, docs)


# ---------------- OUTPUT ----------------
print("\n Answer:\n")
print(final_output["answer"])

print("\n Sources:\n")
for s in final_output["sources"]:
    print(s)