import json
from openai import OpenAI

client = OpenAI()
email = open("email.txt").read()

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{
        "role": "user",
        "content": f"Extract the order id, amount, and reason as JSON:\n{email}",
    }],
)

data = json.loads(resp.choices[0].message.content)  # 💥 crashes here
