from transformers import pipeline

class ResponseGenerator:

    def __init__(self):
        # SAFE + UNIVERSAL pipeline (works in ALL versions)
        self.llm = pipeline(
            "text-generation",
            model="google/flan-t5-base"
        )

    def generate(self, prompt):
        result = self.llm(
            prompt,
            max_new_tokens=256,
            do_sample=False
        )

        return result[0]["generated_text"]