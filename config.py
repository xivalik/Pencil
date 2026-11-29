import os

from dotenv import load_dotenv

load_dotenv()  # put this at the top, before reading the token

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
