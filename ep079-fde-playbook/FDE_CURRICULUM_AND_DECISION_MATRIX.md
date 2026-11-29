# The Forward Deployed AI Engineer (FDE) 6-Module Curriculum & Decision Matrix

## 1. The 5 Daily Activities of a Forward Deployed AI Engineer
1. **Workflow Scoping & Cost/Latency Budgeting:** Translate vague business requests into measurable SLAs, abstention rules, and unit economics before touching prompts.
2. **Eval-First Engineering:** Build a 20–50 case automated regression harness (happy paths, table edge cases, multi-hop traps, adversarial prompt injections) on Day 1.
3. **Private Data & Hybrid Retrieval Plumbing:** Parse messy PDFs/tables (`Docling`), index locally with dense embeddings (`nomic-embed-text` / `bge-m3`) + lexical `BM25` + entity graphs (`GraphRAG`).
4. **Deterministic Orchestration & Trust Boundaries:** Enforce `Pydantic` / JSON schemas, explicit state machines (`LangGraph` / Python DAGs), read-only MCP/SQL tools, and PII Airlocks so raw secrets never leak to public APIs.
5. **Production Telemetry & Model Distillation:** Trace `prompt_eval_count`, latency, and failure clusters; distill proven frontier workflows into fast local `3B–8B` LoRA adapters when volume scales.

## 2. The 8-Technique Decision Matrix (When to Use What)

| Situation on the Client Desk | Right Technique | Why Frontier-Only Wrappers Fail |
| :--- | :--- | :--- |
| Known rule, checksum, date/math | **1. Plain Python / SQL / Regex** | 1,000x slower, costs money, can hallucinate |
| Messy text -> typed DB columns | **2. Local LLM + JSON Schema** | Leaks private records at high daily volume |
| Private docs + exact SKUs/tables | **3. Hybrid RAG (BM25 + Vectors)** | Context truncation + split tables + fake citations |
| Multi-hop relationships across docs | **4. Local GraphRAG + Vector DB** | Pure vector search misses entity-to-entity chains |
| Live database balances / arithmetic | **5. Tool Calling / MCP + Python** | LLMs fumble cross-section math in raw text |
| Multi-step workflow + human sign-off | **6. Explicit State Graph (LangGraph)** | Autonomous ReAct loops spin infinitely in prod |
| Hard legal/strategic reasoning on PII | **7. Hybrid Airlock (Local + Frontier)** | Sending raw SSNs/contracts violates compliance |
| 100k+ calls/day under 150ms budget | **8. LoRA Distillation (Local 3B/8B)** | Frontier API latency & token bills explode |

## 3. The 6-Module Learning Path + Primer Playlists

- **Module 1: Runtime, Hardware & Hybrid Gateways**
  - *Foundation Primers:* Primer Track 1 (`Ep 02` Tokens, `Ep 03` Embeddings, `Ep 04` Context Windows, `Ep 06` VRAM, `Ep 07` Ollama, `Ep 08` Quantization)
  - *Hands-On Builds:* **Episode 79** (Hybrid Airlock) & **Episode 81** (Async Python, Pydantic & Model Routing)
- **Module 2: Grounded Enterprise Retrieval (Hybrid RAG & GraphRAG)**
  - *Foundation Primers:* Primer Track 2 (`Ep 11` Structured Output, `Ep 13` Vector DBs, `Ep 14` Build Local RAG, `Ep 15` Chunking, `Ep 16` Reranking)
  - *Hands-On Builds:* **Episode 80** (42-Page Contract RAG: `40% -> 95%`)
- **Module 3: Deterministic Tool Loops, SQL & MCP**
  - *Foundation Primers:* Primer Track 3 (`Ep 19` ReAct Agents, `Ep 20` Tool Calling, `Ep 21` MCP)
  - *Hands-On Builds:* **Episode 82** (Solving Multi-Hop Contract Math with MCP + Read-Only SQL)
- **Module 4: Explicit State Machines (`LangGraph` / Python DAGs)**
  - *Hands-On Builds:* **Episode 84** (Replacing Fragile Agent Loops with Auditable State Graphs)
- **Module 5: Automated Evals, Tracing & Regression Gates**
  - *Hands-On Builds:* **Episode 83** (Eval Suites in CI) & **Episode 86** (OpenTelemetry Tracing)
- **Module 6: Enterprise Security, RBAC & LoRA Distillation**
  - *Hands-On Builds:* **Episode 85** (Distilling Frontier Traces to Local 8B) & **Episode 87** (RBAC Retrieval & Injection Defense)
