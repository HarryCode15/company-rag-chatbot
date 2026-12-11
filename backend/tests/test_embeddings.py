
from ingestion import chunk_text
from embeddings import generate_embeddings

sample_text = """
Our company provides consutation and adiction solutions.

We specialize in enterprise consoultation and mental infrastructure.
"""

# Step 1: Split text
chunks = chunk_text(sample_text)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}: {chunk}")

# Step 2: Generate embeddings
vectors = generate_embeddings(chunks)

print("\nTotal embeddings:", len(vectors))

if vectors:
    print("Vector dimensions:", len(vectors[0]))
