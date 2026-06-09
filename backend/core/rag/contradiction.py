import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def detect_contradiction(chunks: list[str]) -> bool:
    if len(chunks) < 2:
        return False
    combined = "\n---\n".join(chunks[:4])
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=20,
        messages=[{
            "role": "user",
            "content": f"Do these excerpts contradict each other? Answer only YES or NO.\n\n{combined}",
        }],
    )
    return "YES" in message.content[0].text.upper()
