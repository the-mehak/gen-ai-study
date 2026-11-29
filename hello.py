from openai import OpenAI

client = OpenAI()  # Reads OPENAI_API_KEY from your environment

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Explain APIs in 2 sentences."}]
)

print(response.choices[0].message.content)
