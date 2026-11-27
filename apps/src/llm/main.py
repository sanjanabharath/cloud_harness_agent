import os
import uuid

from dotenv import load_dotenv
from openai import OpenAI
from harness.context.system_prompt import SYSTEM_PROMPT
from cloud.connect_database import Database, get_db
from harness.context.chat_history import load_history, save_message

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

MODEL = "nvidia/nemotron-3.5-super-vl:free"
SYSTEM_PROMPT = {"role": "system", "content": SYSTEM_PROMPT}

def main():
    db = get_db()

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break

        history = load_history(db, session_id="default_session")  # Use a default session ID for simplicity
        messages = [SYSTEM_PROMPT, *history, {"role": "user", "content": user_input}]

        completion = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            extra_body={"reasoning": {"enabled": True}},
        )
        reply = completion.choices[0].message

        # Save only after a successful API call, so failed requests don't leave orphan messages
        save_message(db, session_id="default_session", role="user", content=user_input)
        save_message(db, session_id="default_session", role=reply.role, content=reply.content)

        print(f"\nAssistant: {reply.content}\n")


if __name__ == "__main__":
    try:
        main()
    finally:
        Database().close()