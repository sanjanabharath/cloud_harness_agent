from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=api_key,
)

user_input = input("Enter your question: ")

response = client.chat.completions.create(
  model="nvidia/nemotron-3.5-super-vl:free",
  messages=[
          {
            "role": "user",
            "content": user_input
          }
        ],
  extra_body={"reasoning": {"enabled": True}}
)

response = response.choices[0].message


print(response.content)
