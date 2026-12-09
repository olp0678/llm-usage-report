from dotenv import load_dotenv
import anthropic

load_dotenv()  # reads .env into environment variables
client = anthropic.Anthropic()  # picks up ANTHROPIC_API_KEY automatically

response = client.messages.create(
    model="claude-haiku-5-5",  # cheapest model, fine for testing
    max_tokens=100,            # hard cap on output tokens = cost cap
    messages=[{"role": "user", "content": "In one sentence, what is FinOps?"}],
)

print(response.content[0].text)
print(response.usage)
print(response.model)
