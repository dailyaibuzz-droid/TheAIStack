# The AI Stack — Forward Deployed AI Engineering & Foundation Labs

Official companion code, automated evaluation harnesses, and architectural playbooks for **[The AI Stack](https://www.youtube.com/channel/UCmx7EQ6MPuXQdb2zIzxp8mg)** on YouTube.

Every benchmark and architecture in this repository is built to run **reproducibly on a standard 32 GB Apple Silicon Mac (or Linux/Windows laptop)** — combining local inference ([Ollama](https://ollama.com), `nomic-embed-text`, `Llama`, `Qwen`), vector + lexical search, knowledge graphs, `MCP`, `LangGraph`, and deterministic Python guardrails.

---

## 🚀 Forward Deployed AI Engineering Track (`Ep 079+`)

▶ **Full Series Playlist:** https://www.youtube.com/playlist?list=PLJxWDibM3_jA

| Episode | Repository Folder | Focus & Measured Benchmark |
| :--- | :--- | :--- |
| **[Ep 079](https://youtu.be/vZqQceZtqhw)** | [`ep079-fde-playbook/`](ep079-fde-playbook/) | **The $350K FDE Stack, 8-Technique Decision Matrix & Hybrid Frontier/Local Airlock** (`8/8` accuracy, `0/14` private secrets leaked, `62%` solved locally for `$0`) |
| **[Ep 080](https://youtu.be/lBtunCMPSm0)** | [`ep080-fde-production-rag/`](ep080-fde-production-rag/) | **Why 90% of RAG Apps Fail in Production (Module 2 Build)** — 42-page Enterprise Vendor MSA + 20-Case Automated Eval Suite (`40% -> 80% -> 95%` accuracy for `$0`) |

---

## 🧭 Foundation Primer Playlists & Starter Labs (`Ep 01–48`)

New to tokens, context windows, vector databases, structured outputs, or MCP? Use the Foundation Primer Playlists alongside the starter labs below:

- **Primer Track 1 — LLM & Local Hardware Foundations:** [YouTube Playlist](https://www.youtube.com/playlist?list=PLC1myyuNxSCk) · [`lesson-01-next-word/`](lesson-01-next-word/) · [`lesson-06-attention/`](lesson-06-attention/)
- **Primer Track 2 — Structured Output & RAG Foundations:** [YouTube Playlist](https://www.youtube.com/playlist?list=PLDFVG793cFH4) · [`lesson-11-structured-output/`](lesson-11-structured-output/) · [`lesson-14-rag-pipeline/`](lesson-14-rag-pipeline/) · [`lesson-48-local-rag/`](lesson-48-local-rag/)
- **Primer Track 3 — AI Agents, Tool Calling & MCP:** [YouTube Playlist](https://www.youtube.com/playlist?list=PLZcFU20L48O8) · [`lesson-22-mcp/`](lesson-22-mcp/)
- **Local Fine-Tuning Starter Lab:** [`lesson-47-finetune-local/`](lesson-47-finetune-local/)
- **Complete Foundation Course (in order):** [YouTube Playlist](https://www.youtube.com/playlist?list=PLU4bi5kw8xUI)

---

## ⚙️ Recommended Local Runtime Configuration (32 GB Mac / GPU)

Before running production benchmarks with Ollama, configure your server environment so `/v1/chat/completions` clients never silently fall back to a `4,096`-token window:

```bash
export OLLAMA_CONTEXT_LENGTH=32768
export OLLAMA_FLASH_ATTENTION=1
export OLLAMA_KV_CACHE_TYPE=q8_0
ollama serve
```
