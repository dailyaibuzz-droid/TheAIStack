# Lesson 11 — Structured Output & JSON Mode

The exact files shown in [AI Stack 11]. A messy customer email goes in, a
typed, validated record comes out.

## Files

| File | What it shows |
|---|---|
| `email.txt` | The running example: Dana's messy return-request email |
| `step1_plain.py` | Plain prompting — crashes on `json.loads` (the "Sure! Here is…" problem) |
| `step2_json_mode.py` | JSON mode — valid JSON guaranteed, but any shape |
| `step3_schema.py` | Structured outputs — a Pydantic schema, the exact shape, every time |

## Run it

```bash
pip install openai pydantic
export OPENAI_API_KEY=sk-...
python step3_schema.py
```

Expected output:

```
ReturnRequest(order_id='A-58291', amount=249.99, reason='too loud', refund_to='Visa')
```

## Local, no API key

Running models locally with Ollama? The same idea works via the `format`
parameter, which accepts a JSON schema and enforces it with a grammar:

```bash
ollama pull llama3.2
```

```python
import json, ollama
schema = {"type": "object", "properties": {
    "order_id": {"type": "string"}, "amount": {"type": "number"},
    "reason": {"type": "string"}, "refund_to": {"type": "string"}},
    "required": ["order_id", "amount", "reason", "refund_to"]}
resp = ollama.chat(model="llama3.2", format=schema, messages=[
    {"role": "user", "content": f"Extract the return request:\n{open('email.txt').read()}"}])
print(json.loads(resp.message.content))
```

Remember from the episode: the guarantee covers the **shape**, never the
**truth** — validate values (does the order exist? is the amount within
policy?) before you act on them.
