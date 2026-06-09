import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def generate_answer(question: str, context_chunks: list[str]) -> str:
    context = "\n\n".join(context_chunks)
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=1000,
        system="You are a helpful enterprise knowledge assistant. Answer questions based strictly on the provided context. If the answer is not in the context, say so.",
        messages=[{
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}",
        }],
    )
    return message.content[0].text.strip()
