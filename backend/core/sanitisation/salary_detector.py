import re

SALARY_PATTERNS = [
    r"\$\d[\d,\.]+",
    r"₹\d[\d,\.]+",
    r"salary[:\s]+[\d,\.]+",
    r"compensation[:\s]+[\d,\.]+",
    r"ctc[:\s]+[\d,\.]+",
    r"\b\d{4,7}\s*(per\s*(year|month|annum))?\b",
]

def mask_salary(text: str) -> tuple[str, bool]:
    masked = text
    found = False
    for pattern in SALARY_PATTERNS:
        if re.search(pattern, masked, re.IGNORECASE):
            found = True
            masked = re.sub(pattern, "[SALARY_REDACTED]", masked, flags=re.IGNORECASE)
    return masked, found
