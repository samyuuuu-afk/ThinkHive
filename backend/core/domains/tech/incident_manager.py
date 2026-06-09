import anthropic
from config import ANTHROPIC_API_KEY, LLM_MODEL
from db.mongodb_client import get_db
from datetime import datetime

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def analyse_incident(description: str, org_id: str) -> dict:
    message = client.messages.create(
        model=LLM_MODEL,
        max_tokens=600,
        messages=[{
            "role": "user",
            "content": f"Analyse this incident and provide: severity (P1-P4), root cause hypothesis, and immediate actions.\n\n{description}",
        }],
    )
    result = {"analysis": message.content[0].text.strip(), "org_id": org_id}
    db = get_db()
    await db.incidents.insert_one({**result, "description": description, "created_at": datetime.utcnow()})
    return result
