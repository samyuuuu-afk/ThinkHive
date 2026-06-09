import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def analyse_supplier_doc(text: str) -> dict:
    snippet = text[:2000]
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=400,
        messages=[{
            "role": "user",
            "content": f"Analyse this supplier document. Extract: supplier name, product categories, payment terms, delivery terms, and any red flags.\n\n{snippet}",
        }],
    )
    return {"analysis": message.content[0].text.strip()}
