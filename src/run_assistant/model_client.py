"""Create an OpenAI SDK client that sends requests to OpenRouter."""


import os

from openai import OpenAI
from dotenv import load_dotenv


OPENROUTER_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "openai/gpt-5-mini"


def create_client() -> OpenAI:
    """Read the key only when a live request is requested."""
    load_dotenv(".env", override=True)
    key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Set OPENROUTER_API_KEY before running a live example.")

    return OpenAI(
        base_url=OPENROUTER_URL,
        api_key=key,
        timeout=30.0,
        max_retries=0,
    )
