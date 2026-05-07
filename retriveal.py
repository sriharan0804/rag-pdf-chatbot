class Retriever:

    def __init__(self, vector_store):

        self.vector_store = vector_store

    def retrieve(self, query, k=3):

        return self.vector_store.search(query, k=k)

    def get_relevant_docs(self, query, k=3):
        
        return self.retrieve(query, k)