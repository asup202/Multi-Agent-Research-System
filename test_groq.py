
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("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")
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Briefly explain the importance of fast AI inference."
        }
    ]
)

print(response.choices[0].message.content)
