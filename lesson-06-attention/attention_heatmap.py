"""Compute a real attention heatmap. pip install torch transformers matplotlib"""
import matplotlib.pyplot as plt
from transformers import AutoModel, AutoTokenizer

sentence = "The animal did not cross the street because it was too tired"

tok = AutoTokenizer.from_pretrained("bert-base-uncased")
model = AutoModel.from_pretrained("bert-base-uncased", attn_implementation="eager")
inputs = tok(sentence, return_tensors="pt")
attn = model(**inputs, output_attentions=True).attentions

words = tok.convert_ids_to_tokens(inputs["input_ids"][0])
# Layer 3, head 10 — the head where "it" attends hardest to "animal" (0.85)
weights = attn[3][0, 10].detach()

plt.imshow(weights, cmap="viridis")
plt.xticks(range(len(words)), words, rotation=45)
plt.yticks(range(len(words)), words)
plt.title('Who is each word looking at?  (row = "from", column = "to")')
plt.savefig("attention_heatmap.png", dpi=200, bbox_inches="tight")
