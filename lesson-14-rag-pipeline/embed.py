import ollama
from chunk import chunks                     # the 12 chunks from step two

vectors = [
    ollama.embed(model="nomic-embed-text", input=c["text"])["embeddings"][0]
    for c in chunks
]

print(f"{len(vectors)} chunks -> {len(vectors)} vectors")
print(f"each vector: {len(vectors[0])} numbers")
print(f"vector[0] starts: {[round(x, 3) for x in vectors[0][:5]]} ...")
