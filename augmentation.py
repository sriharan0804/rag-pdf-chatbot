class AugmentationLayer:

    def build_context(self, documents):
        return "\n\n".join([doc.page_content for doc in documents[:3]])

    def create_prompt(self, query, context):
        return f"""
Answer the question using only the context.

Context:
{context}

Question:
{query}

Answer in simple 3-5 sentences:
"""

    def process(self, query, documents):
        context = self.build_context(documents)
        return self.create_prompt(query, context)