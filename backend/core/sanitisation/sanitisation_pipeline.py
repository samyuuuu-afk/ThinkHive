from core.sanitisation.pii_detector import mask_pii
from core.sanitisation.salary_detector import mask_salary
from core.sanitisation.business_rules_engine import apply_rules
from db.mongodb_client import get_db
from datetime import datetime

async def run_sanitisation(doc_id: str, text: str, domain: str, org_id: str, language: str = "en") -> str:
    db = get_db()
    text, pii_found = mask_pii(text, language)
    text, salary_masked = mask_salary(text)
    text, rules_applied = apply_rules(text, domain)

    log = {
        "doc_id": doc_id, "org_id": org_id,
        "pii_found": pii_found, "salary_masked": salary_masked,
        "rules_applied": rules_applied, "created_at": datetime.utcnow(),
    }
    await db.sanitisation_logs.insert_one(log)
    return text
