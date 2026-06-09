import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def translate_to_english(text: str, source_lang: str) -> str:
    if source_lang == "en":
        return text
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=2000,
        messages=[{
            "role": "user",
            "content": f"Translate the following {source_lang} text to English. Return only the translation:\n\n{text}",
        }],
    )
    return message.content[0].text.strip()
