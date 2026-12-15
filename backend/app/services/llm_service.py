
from google import genai
from google.genai import types

from app.core.config import GEMINI_API_KEY

client = genai.Client(
    api_key=GEMINI_API_KEY,
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            initial_delay=2.0,
            attempts=6,
            exp_base=2.0,
            max_delay=30.0,
            jitter=1.0,
            http_status_codes=[503],
        )
    ),
)

MODEL_NAME = "gemini-3.8-flash"


def generate_answer(prompt: str) -> str:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    return response.text or ""
