class AIModel:
    def __init__(self, model_name: str, temperature: float = 0.7):
        self.model_name = model_name
        self.temperature = temperature

    def display_config(self):
        print(f"Model Name: {self.model_name}")
        print(f"Temperature: {self.temperature}")


class ChatService:
    def execute(self, prompt: str) -> str:
        return f"Chat response generated for: '{prompt}'"


class EmbeddingService:
    def execute(self, text: str) -> list[float]:
        return [0.12, -0.45, 0.89]


def run_ai_pipeline(model_name: str, prompt: str, temperature: float = 0.7) -> str:
    """Helper function that initializes the model and runs a chat request."""
    model = AIModel(model_name, temperature)
    model.display_config()

    chat = ChatService()
    return chat.execute(prompt)
