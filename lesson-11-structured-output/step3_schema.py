from openai import OpenAI
from pydantic import BaseModel

class ReturnRequest(BaseModel):
    order_id: str
    amount: float
    reason: str
    refund_to: str

client = OpenAI()
email = open("email.txt").read()

resp = client.chat.completions.parse(
    model="gpt-4o-mini", response_format=ReturnRequest,   # the schema IS the contract
    messages=[{"role": "user", "content": f"Extract the return request:\n{email}"}])

print(resp.choices[0].message.parsed)
# ReturnRequest(order_id='A-58291', amount=249.99, reason='too loud', refund_to='Visa')
