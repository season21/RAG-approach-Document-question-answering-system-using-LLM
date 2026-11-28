
import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

token = os.getenv("HUGGINGFACEHUB_API_KEY")

client = InferenceClient(
    token=token
)

response = client.chat.completions.create(
    model="meta-llama/Llama-3.1-8B-Instruct",
    messages=[
        {
            "role": "user",
            "content": "Explain machine learning in simple words."
        }
    ],
    max_tokens=200
)

print(response.choices[0].message.content)
