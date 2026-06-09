from core.rag.rag_pipeline import run_rag

async def query_product(question: str, org_id: str) -> dict:
    return await run_rag(f"product information: {question}", org_id)
