# System Prompts Chatbot

My first Gemini chatbot with a system instruction. The system instruction is a set of rules sent along with every request, separate from the conversation. In this bot it asks Gemini to be neutral, honest and supportive, and not to lecture.

I made this to see how much one paragraph of instructions can change the way a model talks.

## What it does

- Loads your API key from a `.env` file
- Gives Gemini a system instruction that sets its personality
- Remembers the last 5 exchanges by saving them to `chat_history.json`
- Keeps chatting until you type `exit`
- If a request fails, it prints a "server busy" message instead of crashing

## Run it yourself

```
pip install google-genai python-dotenv
```

Create a `.env` file in the same folder:

```
GEMINI_API_KEY=your_key_here
```

Then:

```
python Chat.py
```

Try changing the system instruction and asking the same question again. That's the fastest way to see what it does.

## Honest note

This is an early version, written before I understood how history should be passed in. It replays old messages by sending them to Gemini again and ignoring the answers, which wastes API calls.

I fixed that later by turning the whole thing into a class. The cleaner version is here: [OBJECT-ORIENTED-AI-ENGINEERING](https://github.com/A71TH3G04T/OBJECT-ORIENTED-AI-ENGINEERING)

I'm keeping this one up because it shows where I started.
