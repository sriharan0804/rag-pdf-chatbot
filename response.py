class ResponseHandler:

    def format_answer(self, answer):
        return answer.strip()

    def get_sources(self, documents):
        sources = []

        for doc in documents:
            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page", "N/A")
            sources.append(f"{source} - Page {page}")

        return list(set(sources))

    def build_response(self, answer, documents):
        return {
            "answer": self.format_answer(answer),
            "sources": self.get_sources(documents)
        }