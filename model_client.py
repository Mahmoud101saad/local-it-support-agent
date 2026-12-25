import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("MODEL_ENDPOINT"),
    api_key="local"
)

def ask_model(messages):
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME"),
        messages=messages,
        max_tokens=256,
        temperature=0.2
    )

    return response.choices[0].message.content