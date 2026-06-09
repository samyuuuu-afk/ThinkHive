from fastapi import HTTPException, status
from rbac.permissions import Permission
from rbac.permission_matrix import has_permission

def require_permission(permission: Permission):
    def checker(current_user: dict):
        role = current_user.get("role", "viewer")
        if not has_permission(role, permission):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permission denied: {permission.value}",
            )
    return checker
