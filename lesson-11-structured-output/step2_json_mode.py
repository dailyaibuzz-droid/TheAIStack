resp = client.chat.completions.create(
    model="gpt-4o-mini",
    response_format={"type": "json_object"},  # JSON mode: valid JSON, any shape
    messages=[{
        "role": "user",
        "content": f"Extract the order id, amount, and reason as JSON:\n{email}",
    }],
)

# Valid JSON — but is it the SHAPE your code expects?
#   {"order_number": "A-58291", "refund": "249.99 USD",
#    "customer_sentiment": "polite", "wants_frother_info": true}
print(resp.choices[0].message.content)
