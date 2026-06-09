from fastapi import Depends, HTTPException, status
from api.dependencies.get_current_user import get_current_user
from rbac.permission_matrix import has_permission
from rbac.permissions import Permission

def require_permission(permission: Permission):
    async def checker(current_user: dict = Depends(get_current_user)):
        role = current_user.get("role", "viewer")
        if not has_permission(role, permission):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Requires permission: {permission.value}",
            )
        return current_user
    return checker
