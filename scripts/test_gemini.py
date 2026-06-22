from backend.core.openrouter_config import client

response = client.chat.completions.create(
    model="openai/gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "What's the purpose of life?"}
    ]
)

print(response.choices[0].message.content)
