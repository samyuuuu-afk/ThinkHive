import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def classify_document(text: str) -> str:
    snippet = text[:1000]
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=50,
        messages=[{
            "role": "user",
            "content": f"Classify this document in one word (policy/report/manual/contract/other):\n\n{snippet}",
        }],
    )
    return message.content[0].text.strip().lower()
