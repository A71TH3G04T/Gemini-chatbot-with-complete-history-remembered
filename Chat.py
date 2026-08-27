import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from your .env file")

client = genai.Client(api_key=api_key)
history_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chat_history.json")

# LOAD HISTORY FIRST
history = []
if os.path.exists(history_file):
    with open(history_file, "r", encoding="utf-8") as file:
        try:
            history = json.load(file)
        except json.JSONDecodeError:
            history = []

system_instruction = """You are a helpful, clear, and respectful AI assistant.
Answer directly and naturally, be honest about uncertainty, and follow the user's instructions.
Do not act like a teacher, principal, parent, or disciplinarian.
Do not assign homework, mention classrooms, scold the user, or use insults.
Use a neutral, supportive conversational tone unless the user requests a different style."""

chat = client.chats.create(
    model="gemini-3.6-flash",
    config=types.GenerateContentConfig(
        system_instruction=system_instruction
    )
)

# REPLAY OLD MESSAGES so the AI actually remembers past sessions
for entry in history[-5]:
    chat.send_message(entry["User"])

print(f"RUNNING: {os.path.abspath(__file__)}")
print("SYSTEM INSTRUCTIONS LOADED")

while True:
    user_input = input("You: ")
    if user_input == "exit":
        break

    try:
        response = chat.send_message(user_input)
        print("AI:", response.text)

        history.append({"User": user_input, "Ai": response.text})
        with open(history_file, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=2)
    except Exception as error:
        print("Server busy, try again:", error)