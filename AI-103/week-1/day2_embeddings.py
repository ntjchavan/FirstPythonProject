
#Practical Python Exercise: Generate Embeddings

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Load a pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Define sentences
sentences = [
    "I love developing software applications.",
    "I enjoy programming and coding.",
    "The weather is very cold today."
]

# 3. Generate embeddings
embeddings = model.encode(sentences)

# 4. Display embedding dimensions
for index, embedding in enumerate(embeddings):
    print(f"Sentence {index + 1}")
    print("Vector dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])
    print()

# 5. Calculate cosine similarity
similarity = cosine_similarity(embeddings)

print("Similarity Matrix:")

for row in similarity:
    print([round(float(value), 3) for value in row])

#Output:
"""
Sentence 1
Vector dimensions: 384
First 5 values: [-0.02297881 -0.04234892  0.02356519 -0.03260845  0.0459947 ]

Sentence 2
Vector dimensions: 384
First 5 values: [-0.01711422 -0.04802372 -0.00216188  0.03513939  0.01913048]

Sentence 3
Vector dimensions: 384
First 5 values: [-0.00013267  0.10776947  0.10921609  0.0689301   0.0030808 ]

Similarity Matrix:
[1.0, 0.726, -0.04]
[0.726, 1.0, -0.037]
[-0.04, -0.037, 1.0]
"""
