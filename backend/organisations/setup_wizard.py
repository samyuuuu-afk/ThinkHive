from organisations.org_manager import create_org
from organisations.feature_toggle import enable_feature

async def run_setup(name: str, domain: str, industry: str, admin_email: str) -> dict:
    org = await create_org({
        "name": name,
        "domain": domain,
        "industry": industry,
        "plan": "free",
        "feature_flags": {},
        "settings": {},
    })
    await enable_feature(org["id"], "rag")
    await enable_feature(org["id"], "semantic_search")
    return org
