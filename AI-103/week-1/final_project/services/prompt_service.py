def create_prompt(question):

    prompt = f"""
    You are a helpful enterprise AI assistant.

    Answer the following question
    in simple and clear language.

    Question:
    {question}
    """

    return prompt