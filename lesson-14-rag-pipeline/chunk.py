from pathlib import Path

chunks = []
for doc in sorted(Path("corpus").glob("*.md")):
    paras = [p.strip() for p in doc.read_text().split("\n\n") if p.strip()]
    for para in paras:                      # one paragraph = one chunk
        chunks.append({"source": doc.name, "text": para})

print(f"{len(chunks)} chunks from {len(list(Path('corpus').glob('*.md')))} documents")
print(f"\nchunk[7] ({chunks[7]['source']}):\n{chunks[7]['text'][:180]}...")
