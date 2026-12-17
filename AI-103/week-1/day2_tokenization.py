
import tiktoken

# Load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

text = "Azure AI development is interesting!"

# Convert text into tokens
tokens = encoding.encode(text)

print("Original Text:", text)
print("Token IDs:", tokens)
print("Token Count:", len(tokens))

# Convert tokens back into text
decoded_text = encoding.decode(tokens)

print("Decoded Text:", decoded_text)

#Output:
"""
Original Text: Azure AI development is interesting!
Token IDs: [79207, 15592, 4500, 374, 7185, 0]
Token Count: 6
Decoded Text: Azure AI development is interesting!
"""
