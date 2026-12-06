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

# BUILD THE PAST CONVERSATION so the AI remembers earlier sessions
past = []
for entry in history[-5:]:
    user_msg = entry.get("User")
    ai_msg = entry.get("Ai")
    if not user_msg or not ai_msg:
        continue
    past.append(types.Content(role="user", parts=[types.Part(text=user_msg)]))
    past.append(types.Content(role="model", parts=[types.Part(text=ai_msg)]))

chat = client.chats.create(
    model="gemini-3.6-flash",
    config=types.GenerateContentConfig(
        system_instruction=system_instruction
    ),
    history=past
)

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
