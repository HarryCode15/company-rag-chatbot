
from embeddings import generate_embeddings
from vector_db import search_chunks, collection

query = "What services does our company provide?"

query_vector = generate_embeddings([query])[0]

results = search_chunks(query_vector, top_k=3)

print("Total stored chunks:", collection.count())

print("\nRelevant results:")

for result in results:
    print("\nSource:", result["metadata"]["source"])
    print("Content:", result["text"])
    print("Distance:", result["distance"])
 