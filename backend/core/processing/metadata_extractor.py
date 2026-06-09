import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL
import json, re

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def extract_metadata(text: str) -> dict:
    snippet = text[:1500]
    prompt = f"""Extract metadata from this document as JSON with keys: title, author, date, department, doc_type.
Return ONLY valid JSON, nothing else.

Document:
{snippet}"""
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = message.content[0].text.strip()
    try:
        return json.loads(raw)
    except Exception:
        return {}
