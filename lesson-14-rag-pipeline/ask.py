import ollama
from embed import chunks, vectors            # our indexed library

question = "Why does RAG beat fine-tuning when the facts keep changing?"

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm = (sum(x * x for x in a) ** 0.5) * (sum(y * y for y in b) ** 0.5)
    return dot / norm

# RETRIEVE: embed the question with the SAME model, rank chunks by similarity
q_vec = ollama.embed(model="nomic-embed-text", input=question)["embeddings"][0]
ranked = sorted(zip(chunks, vectors), key=lambda cv: -cosine(q_vec, cv[1]))
top = [c for c, _ in ranked[:3]]

# AUGMENT: build the grounded prompt
context = "\n\n".join(f"[{c['source']}] {c['text']}" for c in top)
prompt = (f"Answer using ONLY the context below. Cite the source file.\n"
          f"If the answer is not there, say so.\n\n{context}\n\nQ: {question}")

# GENERATE
resp = ollama.generate(model="llama3.2", prompt=prompt)
print("Top source:", top[0]["source"])
print(resp["response"])
