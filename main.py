import os
from dotenv import load_dotenv
from openai import OpenAI
# or you could use xAI’s native SDK if they provide one

# Load environment vars from .env
load_dotenv()

# Your Grok API key (set as XAI_API_KEY in your .env or env)
api_key = os.getenv("XAI_API_KEY")
if not api_key:
    raise RuntimeError("Missing XAI_API_KEY environment variable")

# Initialize client pointed at xAI / Grok endpoint
client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1",  # xAI’s Grok API base URL :contentReference[oaicite:1]{index=1}
)

# Send a chat completion request
response = client.chat.completions.create(
    model="grok-4",  # or “grok-3”, “grok-4-fast”, depending on what your account supports :contentReference[oaicite:2]{index=2}
    messages=[
        {"role": "user", "content": "Write a short bedtime story about a unicorn."}
    ],
    temperature=0.7,
    max_tokens=150,
)

# Print the result
print(response.choices[0].message.content)
