"""
config.py
---------

Loads the OpenAI API key and creates one shared OpenAI client
that every other file imports.
"""

import os

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - import guard
    def load_dotenv():
        return False

try:
    from openai import OpenAI
except ImportError:  # pragma: no cover - import guard
    OpenAI = None

# Load environment variables from the .env file
load_dotenv()

# Create the OpenAI client when an API key is available.
# Without a key, the app continues in a safe fallback mode.
api_key = os.environ.get("OPENAI_API_KEY", "").strip()

if api_key and OpenAI is not None:
    client = OpenAI(api_key=api_key)
else:
    client = None

# Model used throughout the project
MODEL = "gpt-4o-mini"