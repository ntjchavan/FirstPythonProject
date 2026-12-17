import time


class AIService:

    def generate_response(self, prompt):

        try:
            # Simulate an API call
            time.sleep(1)

            if not prompt.strip():
                raise ValueError("Prompt cannot be empty")

            return {
                "success": True,
                "answer": (
                    "This is a simulated AI response. "
                    "Your question was processed successfully."
                )
            }

        except ValueError as error:

            return {
                "success": False,
                "error": str(error)
            }