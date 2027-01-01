
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
ELEVEN_API_KEY = os.getenv("ELEVEN_API_KEY")

WAKE_WORD = os.getenv("WAKE_WORD") or "Good Morning"

MODEL_NAME = os.getenv("MODEL_NAME") or "llama-3.1-8b-instant"

MAX_HISTORY = int(os.getenv("MAX_HISTORY") or 6)
