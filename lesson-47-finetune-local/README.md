# Lab 47 — Fine-Tune Your Own Local AI Model (LoRA)

Companion to **[AI Stack 47]**. Teach a 3B model one strict skill (house-style
commit messages), then run it in Ollama.

## Path A — NVIDIA GPU / free Colab

```bash
uv run validate_data.py data/commit_style.jsonl   # never train on unvalidated data
# On Colab: !pip install unsloth, upload the jsonl, run:
python train_unsloth.py                            # ~minutes on free tier
ollama create commit-writer -f Modelfile
ollama run commit-writer "Cache exchange rates for an hour"
```

## Path B — Mac (Apple Silicon, MLX)

```bash
uv add mlx-lm
# MLX expects {"messages": [...]} chat JSONL too (train/valid split it first)
mlx_lm.lora --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --train --data data/ --iters 300 --num-layers 16
mlx_lm.fuse --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --adapter-path adapters --save-path fused --export-gguf
# then: ollama create commit-writer -f Modelfile (point FROM at the gguf)
```

## The three knobs (only these)

| Knob | Start | Symptom it fixes |
|------|-------|------------------|
| epochs | 1–3 | eval loss climbing while train loss falls = too many |
| learning rate | 2e-4 | loss jumping wildly = too high; flat = too low |
| LoRA rank | 16 | style not sticking = try 32; overfitting tiny data = 8 |

Extend `data/commit_style.jsonl` to ~300 examples for real results; hold out 10%
as your exam set. Quality crushes quantity — your worst examples are your ceiling.
