from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY"
)

response = client.responses.create(
    model="gpt-5.5",
    input="안녕하세요!"
)

print(response.output_text)