def compute_confidence(chunks: list[dict]) -> float:
    if not chunks:
        return 0.0
    top_score = chunks[0].get("score", 0)
    if top_score >= 0.85:
        return 0.95
    if top_score >= 0.70:
        return 0.75
    if top_score >= 0.55:
        return 0.55
    return 0.30
