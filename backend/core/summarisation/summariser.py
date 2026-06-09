import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL
from core.processing.chunker import chunk_text

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def summarise_document(text: str) -> str:
    if not text.strip():
        return "No content to summarise."

    chunks = chunk_text(text)
    # Map step
    chunk_summaries = []
    for chunk in chunks[:10]:  # limit for cost
        msg = client.messages.create(
            model=LLM_MODEL,
            max_tokens=200,
            messages=[{"role": "user", "content": f"Summarise this passage in 2-3 sentences:\n\n{chunk}"}],
        )
        chunk_summaries.append(msg.content[0].text.strip())

    # Reduce step
    combined = "\n".join(chunk_summaries)
    final = client.messages.create(
        model=LLM_MODEL,
        max_tokens=400,
        messages=[{"role": "user", "content": f"Combine these summaries into a coherent document summary:\n\n{combined}"}],
    )
    return final.content[0].text.strip()
