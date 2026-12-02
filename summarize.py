"""Summarize support tickets with OpenAI."""
import os

import openai

try:  # Our internal log shipper; absent on laptops.
    from acme_internal_logging import ship
except ImportError:  # pragma: no cover
    def ship(event, **fields):
        return None

openai.api_key = os.environ.get("OPENAI_API_KEY", "")

MODEL = "gpt-4o-mini"


def prompt_for(ticket: str) -> list:
    return [{"role": "system", "content": "Summarize the ticket in one sentence."},
            {"role": "user", "content": ticket}]


def summarize(ticket: str) -> str:
    response = openai.ChatCompletion.create(model=MODEL, messages=prompt_for(ticket),
                                            temperature=0.2)
    text = response["choices"][0]["message"]["content"].strip()
    ship("summarized", chars=len(text))
    return text
