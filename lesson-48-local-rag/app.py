"""Chat with your own notes — the query half of RAG ([AI Stack 14]).

embed question -> retrieve top chunks (cosine + HNSW, [AI Stack 46])
-> assemble an honest, cited prompt ([AI Stack 43]) -> answer locally.

Run:  uv run app.py          (after: uv run ingest.py)
"""

from __future__ import annotations

import sys

import chromadb
import ollama

CHAT_MODEL = "llama3.2"  # swap for your fine-tuned model from lesson 47
EMBED_MODEL = "nomic-embed-text"
TOP_K = 4
DB_DIR = "db"

SYSTEM = (
    "You answer questions using ONLY the provided context. "
    "Cite the source file for every claim, like [notes.md]. "
    "If the context does not contain the answer, say you don't know."
)


def retrieve(collection: chromadb.Collection, question: str) -> list[tuple[str, str]]:
    """Return (chunk_text, source_file) for the TOP_K nearest chunks."""
    q_vec = ollama.embed(model=EMBED_MODEL, input=[question]).embeddings[0]
    hits = collection.query(query_embeddings=[q_vec], n_results=TOP_K)
    docs = hits["documents"][0]
    metas = hits["metadatas"][0]
    return [(doc, meta["source"]) for doc, meta in zip(docs, metas)]


def build_prompt(question: str, passages: list[tuple[str, str]]) -> str:
    context = "\n\n".join(f"[{source}]\n{doc}" for doc, source in passages)
    return f"Context:\n{context}\n\nQuestion: {question}"


def main() -> None:
    collection = chromadb.PersistentClient(path=DB_DIR).get_or_create_collection("notes")
    if collection.count() == 0:
        sys.exit("The store is empty — run `uv run ingest.py` first.")

    print(f"Chatting over {collection.count()} chunks. Ctrl-C or 'exit' to quit.")
    while True:
        try:
            question = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not question or question.lower() in {"exit", "quit"}:
            break

        passages = retrieve(collection, question)
        stream = ollama.chat(
            model=CHAT_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": build_prompt(question, passages)},
            ],
            stream=True,
        )
        print("ai> ", end="", flush=True)
        for part in stream:
            print(part.message.content, end="", flush=True)
        print(f"\n    (sources: {', '.join(sorted({s for _, s in passages}))})")


if __name__ == "__main__":
    main()
