"""Ingest a folder of notes into a local Chroma vector store.

The indexing half of RAG ([AI Stack 14]): read -> chunk -> embed -> store.
Run:  uv run ingest.py [notes_folder]     (default: sample_notes/)
"""

from __future__ import annotations

import sys
from pathlib import Path

import chromadb
import ollama

EMBED_MODEL = "nomic-embed-text"  # specialist embedder, not the chat model ([AI Stack 03])
CHUNK_WORDS = 300  # one coherent thought per chunk ([AI Stack 16])
OVERLAP_WORDS = 50  # so a sentence straddling a boundary is never orphaned
DB_DIR = "db"


def chunk_text(text: str) -> list[str]:
    """Split into ~CHUNK_WORDS-word chunks with OVERLAP_WORDS of overlap."""
    words = text.split()
    if not words:
        return []
    chunks, start = [], 0
    while start < len(words):
        end = start + CHUNK_WORDS
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = end - OVERLAP_WORDS
    return chunks


def main() -> None:
    notes_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("sample_notes")
    files = sorted(p for p in notes_dir.rglob("*") if p.suffix.lower() in {".md", ".txt"})
    if not files:
        sys.exit(f"No .md or .txt files found under {notes_dir}/")

    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_or_create_collection("notes")

    total = 0
    for path in files:
        chunks = chunk_text(path.read_text(encoding="utf-8", errors="ignore"))
        if not chunks:
            continue
        vectors = ollama.embed(model=EMBED_MODEL, input=chunks).embeddings
        collection.add(
            ids=[f"{path.name}:{i}" for i in range(len(chunks))],
            embeddings=list(vectors),
            documents=chunks,
            # The metadata tag is the future citation, not bookkeeping.
            metadatas=[{"source": path.name, "chunk": i} for i in range(len(chunks))],
        )
        total += len(chunks)
        print(f"  {path.name}: {len(chunks)} chunks")

    print(f"Done. {total} chunks from {len(files)} files -> ./{DB_DIR}")


if __name__ == "__main__":
    main()
