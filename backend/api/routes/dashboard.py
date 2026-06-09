from fastapi import APIRouter, Depends
from api.dependencies.get_current_user import get_current_user
from organisations.domain_resolver import resolve_domain

router = APIRouter()

@router.get("/")
async def get_dashboard(current_user: dict = Depends(get_current_user)):
    domain = await resolve_domain(current_user["org_id"])
    return {"domain": domain, "org_id": current_user["org_id"], "user": current_user.get("email")}
