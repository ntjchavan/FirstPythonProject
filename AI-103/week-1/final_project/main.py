from services.prompt_service import create_prompt
from services.ai_service import AIService


def main():

    question = input("Ask your AI assistant: ")

    prompt = create_prompt(question)

    ai_service = AIService()

    response = ai_service.generate_response(prompt)

    if response["success"]:

        print("\nAI Response:")
        print(response["answer"])

    else:

        print("Error:", response["error"])


if __name__ == "__main__":
    main()