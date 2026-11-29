# Episode 079 — Forward Deployed AI Engineer Playbook & Hybrid Airlock Stack

Runnable companion repository for **The AI Stack — Episode 79**:
*Forward Deployed AI Engineer: The $350K Stack & When to Use What*.

Everything in this repository runs **100% locally on your own machine** (tested on an Apple Silicon M2 Max, 32 GB RAM) using [Ollama](https://ollama.com) (`llama3.2` + `nomic-embed-text`) and clean Python.

## What's Inside

1. **`fde_decision_matrix.py` — The 8-Technique Architectural Decision Simulator**
   Evaluates 8 realistic enterprise client tickets against latency, daily volume, determinism, live state, multi-hop entity relationships, and regulated data boundaries — showing why *"just send everything to a Frontier Agent API"* fails 7 of 8 production gates, and mapping each problem to the right engineering layer:
   - `1.` Deterministic Python / SQL (Zero LLM)
   - `2.` Local LLM + Strict Pydantic / JSON Schema
   - `3.` Hybrid RAG (`BM25` + Dense Vector DB + Deterministic Quote Gate) -> *Deep-dived in Episode 80*
   - `4.` Local GraphRAG (Entity Knowledge Graph + Vector DB)
   - `5.` Deterministic Tool Loops / MCP + Read-Only SQL -> *Deep-dived in Episode 82*
   - `6.` Explicit State Graphs (`LangGraph` / Python DAGs + Human Approval Gates) -> *Deep-dived in Episode 84*
   - `7.` Hybrid Frontier + Local Trust-Boundary Airlock
   - `8.` LoRA Distillation onto Small Local Models (`3B–8B`)

2. **`fde_hybrid_airlock.py` — Hybrid Frontier + Local Privacy Architecture ("Intelligence From the Frontier, Secrets Stay Home")**
   Demonstrates how to combine:
   - **Local Embeddings (`nomic-embed-text`) + Hybrid Vector/BM25 Index** inside your home/VPC boundary,
   - **Local Entity Knowledge Graph (`GraphRAG`)** connecting clients, tiers, subprocessors, waivers, and incidents,
   - **Deterministic PII / Contract Airlock Vault** replacing names, SSNs, MRNs, account IDs, subnets, and dollar figures with symbolic placeholders (`CLIENT_ORG_A`, `WAIVER_TOKEN_X`, `BASE_FEE_UNIT`),
   - **Selective Frontier Escalation + Local Re-Hydration** so 62%+ of routine lookups stay 100% local for `$0`, while complex cross-clause reasoning gets frontier-grade logic with **0 sensitive bytes ever leaving home**.

3. **`FDE_CURRICULUM_AND_DECISION_MATRIX.md` — The Complete 6-Module Study & Career Roadmap**
   Maps every module to the channel's Foundation Primer Playlists (`Ep 01–48`) and upcoming hands-on builds (`Ep 80+`).

## Quickstart

```bash
ollama pull llama3.2
ollama pull nomic-embed-text

python3 fde_decision_matrix.py
python3 fde_hybrid_airlock.py
```

## Next Step: Episode 080 (Module 2 Build)
Jump straight into [`ep080-fde-production-rag`](../ep080-fde-production-rag), where we take a 42-page enterprise vendor contract through a 20-question automated eval suite and push accuracy from `40%` to `95%` for `$0`.
