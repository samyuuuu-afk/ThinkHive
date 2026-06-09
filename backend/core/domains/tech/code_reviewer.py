import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def review_code(code: str, language: str = "python") -> dict:
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=800,
        messages=[{
            "role": "user",
            "content": f"Review this {language} code for bugs, security issues, and improvements. Be concise.\n\n```{language}\n{code}\n```",
        }],
    )
    return {"review": message.content[0].text.strip()}
