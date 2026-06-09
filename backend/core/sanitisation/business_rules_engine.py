import yaml, re, os

RULES_DIR = os.path.join(os.path.dirname(__file__), "rules")

def load_rules(domain: str) -> list[dict]:
    path = os.path.join(RULES_DIR, f"{domain}_rules.yaml")
    if not os.path.exists(path):
        return []
    with open(path) as f:
        data = yaml.safe_load(f) or {}
    return data.get("rules", [])

def apply_rules(text: str, domain: str) -> tuple[str, list]:
    rules = load_rules(domain)
    applied = []
    for rule in rules:
        pattern = rule.get("pattern", "")
        replacement = rule.get("replacement", "[REDACTED]")
        if re.search(pattern, text, re.IGNORECASE):
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
            applied.append(rule.get("name", pattern))
    return text, applied
