"""
llm_client.py
─────────────
Pre-provided. Do NOT modify this file.

Provides a single OpenAI client instance that routes every request
through the OpenRouter API for logging and cost tracking.

Usage
-----
    from llm_client import client, MODEL

    response = client.chat.completions.create(
        model=MODEL,
        messages=[...],
    )
"""

import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

_OPENROUTER_BASE = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
_OPENROUTER_API_KEY = os.environ["OPENROUTER_API_KEY"]

# Default model for all agent calls in Module 1.
MODEL = "openai/gpt-6-luna"

client = OpenAI(
    api_key=_OPENROUTER_API_KEY,          # OpenRouter key doubles as the auth token.
    base_url=_OPENROUTER_BASE,
)
