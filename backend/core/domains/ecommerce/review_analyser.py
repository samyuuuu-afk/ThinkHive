import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def analyse_reviews(reviews: list[str]) -> dict:
    combined = "\n".join(f"- {r}" for r in reviews[:20])
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=500,
        messages=[{
            "role": "user",
            "content": f"Analyse these customer reviews. Give overall sentiment, top positives, and top complaints.\n\n{combined}",
        }],
    )
    return {"analysis": message.content[0].text.strip()}
