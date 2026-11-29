import ollama

sentence = "After living in Tokyo for ten years, she was completely fluent in"

for city in ["Tokyo", "Madrid", "Cairo"]:
    prompt = sentence.replace("Tokyo", city)
    resp = ollama.generate(
        model="llama3.2",
        prompt=prompt,
        options={"num_predict": 2, "temperature": 0},
    )
    print(f'{city:8} -> "...fluent in {resp["response"].strip()}"')
