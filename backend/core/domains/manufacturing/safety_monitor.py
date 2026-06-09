from core.domains.manufacturing.alert_engine import create_alert

SAFETY_KEYWORDS = ["hazard", "accident", "spill", "fire", "leak", "injury", "emergency"]

async def check_safety_event(org_id: str, event_text: str):
    text_lower = event_text.lower()
    for keyword in SAFETY_KEYWORDS:
        if keyword in text_lower:
            await create_alert(org_id, f"Safety Event Detected: {keyword}", event_text, severity="critical")
            return True
    return False
