"""LoRA fine-tune a small model with Unsloth (NVIDIA GPU / free Colab tier).

QLoRA = 4-bit base model ([AI Stack 08]) + trained adapters ([AI Stack 33]).
Mac users: skip this file and use the MLX path in the README instead.

Colab: paste this file into a cell after
    !pip install unsloth
and upload data/commit_style.jsonl.
"""

from datasets import load_dataset
from trl import SFTConfig, SFTTrainer
from unsloth import FastLanguageModel

BASE_MODEL = "unsloth/Llama-3.2-3B-Instruct"  # 3B class: fits free-tier VRAM
MAX_SEQ_LEN = 2048

# 1. Base model, 4-bit.
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=BASE_MODEL,
    max_seq_length=MAX_SEQ_LEN,
    load_in_4bit=True,
)

# 2. Attach LoRA adapters. Rank 16 is the workhorse — one of the only
#    three knobs that matter (epochs, learning rate, rank).
model = FastLanguageModel.get_peft_model(
    model,
    r=16,
    lora_alpha=16,
    lora_dropout=0,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                    "gate_proj", "up_proj", "down_proj"],
)

# 3. Dataset: JSONL chat rows -> chat-template text.
dataset = load_dataset("json", data_files="data/commit_style.jsonl", split="train")
dataset = dataset.map(
    lambda row: {
        "text": tokenizer.apply_chat_template(
            row["messages"], tokenize=False, add_generation_prompt=False
        )
    }
)

# 4. Train. Watch the loss fall and flatten; if eval loss turns UP while
#    train loss keeps falling, that's overfitting -> fewer epochs.
trainer = SFTTrainer(
    model=model,
    tokenizer=tokenizer,
    train_dataset=dataset,
    args=SFTConfig(
        dataset_text_field="text",
        max_seq_length=MAX_SEQ_LEN,
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        num_train_epochs=2,          # knob 1 — start low
        learning_rate=2e-4,          # knob 2 — touch last
        logging_steps=1,
        output_dir="outputs",
        seed=3407,
    ),
)
trainer.train()

# 5. Export: merged GGUF the local runner speaks ([AI Stack 08]).
model.save_pretrained_gguf("gguf", tokenizer, quantization_method="q4_k_m")
print("Done -> gguf/  (import with the Modelfile in this folder)")
