import ollama

resp = ollama.generate(
    model="llama3.2",
    prompt=(
        "List three published academic papers about sleep spindles "
        "in octopuses. Give the title, authors, journal, and year."
    ),
)
print(resp["response"])

# Now go search for these papers. They do not exist.
