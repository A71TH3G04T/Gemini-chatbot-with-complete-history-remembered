# Gemini Chatbot with Memory

A terminal chatbot that remembers you between runs. Every message and reply is saved to a JSON file, and when the bot starts again it loads the last 5 exchanges back into the conversation.

It grew out of my [System-Prompts-Chatbot](https://github.com/A71TH3G04T/System-Prompts-Chatbot): still a Gemini chat with a system instruction, now with memory.

## How the memory works

The Gemini API doesn't remember anything between requests, so the bot does the remembering itself:

1. After every reply, the exchange is added to `chat_history.json`. The file is created on the first run.
2. When the bot starts, it reads the file and turns the last 5 exchanges into Gemini messages, as `user` and `model` turns.
3. Those messages are passed in as `history` when the chat is created, so Gemini starts already knowing them.

If the file is missing or broken, the bot starts with an empty history instead of crashing.

## Run it yourself

```
pip install -r requirements.txt
```

Create a `.env` file in the same folder:

```
GEMINI_API_KEY=your_key_here
```

Then:

```
python Chat.py
```

Tell it your name, type `exit`, run it again and ask what your name is.

`chat_history.json` holds your real conversations, so it's listed in `.gitignore` and never uploaded.

## How it grew

The first version replayed old messages by sending them to Gemini again and throwing away the answers. That wasted API calls and didn't restore anything. Passing the saved exchanges in as `history` fixed it.

After this, I rebuilt the same memory as a reusable class: [OBJECT-ORIENTED-AI-ENGINEERING](https://github.com/A71TH3G04T/OBJECT-ORIENTED-AI-ENGINEERING)

## Built with

Python, `google-genai` and `python-dotenv`.
