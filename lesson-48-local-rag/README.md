# Lab 48 — Build a Local AI That Knows Your Files

Companion to **[AI Stack 48]**. A complete, fully local RAG application:
no API keys, no cloud, nothing leaves your machine.

```
your notes/ ──ingest.py──> Chroma (vectors + citations)
question ──app.py──> embed -> retrieve top-4 -> cited prompt -> local answer
```

## Run it

```bash
# 1. Models (one time)
ollama pull llama3.2            # chat model      [AI Stack 07]
ollama pull nomic-embed-text    # embedding model [AI Stack 03]

# 2. Environment
uv sync

# 3. Index the sample notes (or point at your own folder)
uv run ingest.py                # or: uv run ingest.py ~/my-notes

# 4. Chat
uv run app.py
```

Try: `what did I decide about the garden?` — the answer should cite
`garden-plan.md`.

## Make it yours

- Point `ingest.py` at your real notes folder.
- Fine-tuned a model in [lab 47](../lesson-47-finetune-local/)? Set
  `CHAT_MODEL = "commit-writer"` (one string) — your model, your retrieval,
  your documents.

## When it breaks — the failure→episode map

| Symptom | Cause | Fix in episode |
|---------|-------|----------------|
| Plausible chunk retrieved, doesn't answer the question | similarity ≠ relevance | [AI Stack 16] chunking & re-ranking |
| Model ignores context, freelances | prompt/temperature | [AI Stack 05] + [AI Stack 31] evals |
| Multi-hop questions across files fail | plain-vector ceiling | [AI Stack 17] GraphRAG, [AI Stack 18] agentic RAG |
| Anyone else's text enters your notes | hostile instructions in-context | [AI Stack 44] prompt injection |
