
class AIModel:
    def __init__(self, model_name: str, temperature: float = 0.7):
        self.model_name = model_name
        self.temperature = temperature

    def display_config(self):
        print(f"Model Name: {self.model_name}")
        print(f"Temperature: {self.temperature}")


class ChatService:
    def execute(self, prompt: str) -> str:
        # Simulated response from an AI model
        return f"Chat response generated for: '{prompt}'"

class EmbeddingService:
    def execute(self, text: str) -> list[float]:
        print(f"Generating embedding for: '{text}'")
        return [0.1, 0.2, 0.3]  # Simulated embedding

chat = ChatService()
print(chat.execute("Hello, how are you?"))

embedder = EmbeddingService()
print(embedder.execute("This is a sample text for embedding."))
