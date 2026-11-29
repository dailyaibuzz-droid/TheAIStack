# Episode 080 — Production RAG & Automated Evals (Forward Deployed AI Engineering · Module 2)

Runnable companion repository for **The AI Stack — Episode 80**:
*Why 90% of RAG Apps Fail in Production (Forward Deployed AI Engineering)*.
*(New to the series? Start with **Episode 79 (`ep079-fde-playbook`)** for the complete 6-Module FDE Curriculum & Hybrid Frontier + Local Architecture Map.)*

Everything in this folder runs **100% locally for $0** on a standard laptop (tested on an Apple Silicon M2 Max, 32 GB RAM) using [Ollama](https://ollama.com) (`llama3.2` + `nomic-embed-text`) and plain Python — zero frameworks, zero cloud API keys, zero data leaving your machine.

## What This Reproduces

1. **Trap 1 — Silent Context Truncation (`4,096` Default & `/v1` Endpoint Foot-Gun):**
   Feeds a realistic 113 KB (~22,000-token) Enterprise Master Services Agreement (`acme_msa_and_security_42p.md`) into default 4K context and inspects `prompt_eval_count` to prove early clauses (`$150,000` Early Termination Fee in Section 2.4) are silently dropped with `HTTP 200 OK`.
2. **Trap 2 — Naive Tutorial Vector RAG (`140-word` Fixed Chunks + Pure Cosine):**
   Demonstrates how fixed-word chunking saws Markdown SLA tables (`Table 7.1`) in half, loses section headers, misses exact SKU/clause identifiers (`SKU-ENT-GOLD`, `W-19`), and hallucinates on unanswerable/adversarial questions.
3. **The Forward Deployed Engineering Fix (`fde_prod_rag`):**
   - **Structure-Aware Table & Section Chunker:** Preserves Markdown tables whole and prepends `[Section X — Title]` breadcrumbs to every chunk while stripping untrusted prompt-injection markers.
   - **Hybrid Retrieval (`BM25` + `nomic-embed-text` Dense Vectors via Reciprocal Rank Fusion):** Captures both exact SKU/section tokens and semantic paraphrases.
   - **Deterministic Citation + Abstention Guardrail:** Enforces a JSON output contract (`status`, `answer`, `section`, `verbatim_quote`) and runs a deterministic Python quote-verification check before returning any answer.
4. **20-Case Automated Eval Suite (`eval_suite_20.json`):**
   Grades all three pipelines head-to-head across early-document clauses, SLA table cells, cross-section lookups, prompt-injection traps, and unanswerable abstention checks.

## Quickstart (3 Commands)

```bash
ollama pull llama3.2
ollama pull nomic-embed-text

python3 generate_enterprise_corpus.py
python3 fde_rag_eval.py
```

Full per-question results and token counts are written to `results/eval_results.json` and `results/summary.txt`.

## Make It Your Own Portfolio Project

1. Drop a messy multi-table Markdown/PDF export from a public SEC 10-K or vendor policy into `sample_data/`.
2. Add 15 domain-specific questions (including 3 unanswerable traps) to `eval_suite_20.json`.
3. Add a cross-encoder reranker or multi-hop query decomposition step to solve `Q16` (cross-section arithmetic) and push your eval score to `20/20`.
