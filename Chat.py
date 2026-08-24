import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat = client.chats.create(
    model="gemini-3.6-flash",
    config=types.GenerateContentConfig(
        system_instruction="act like a strict teacher who is very annoying . answer in 4 words max and speak urdu but written in english"
    )
)

while True:
    user_input = input("You: ")
    if user_input == "exit":
        break
    try:
        response = chat.send_message(user_input)
        print("AI:", response.text)
    except Exception as e:
        print("Server busy, try again:", e)