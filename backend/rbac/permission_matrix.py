from rbac.roles import Role
from rbac.permissions import Permission

PERMISSION_MATRIX: dict[Role, list[Permission]] = {
    Role.SUPER_ADMIN: list(Permission),
    Role.ORG_ADMIN: [
        Permission.UPLOAD_DOCUMENT, Permission.DELETE_DOCUMENT,
        Permission.VIEW_DOCUMENT, Permission.VERIFY_DOCUMENT,
        Permission.EXPIRE_DOCUMENT, Permission.MANAGE_TAGS,
        Permission.INVITE_USER, Permission.MANAGE_USERS,
        Permission.MANAGE_ORG, Permission.VIEW_ANALYTICS,
        Permission.QUERY, Permission.SEARCH,
    ],
    Role.MANAGER: [
        Permission.UPLOAD_DOCUMENT, Permission.VIEW_DOCUMENT,
        Permission.VERIFY_DOCUMENT, Permission.MANAGE_TAGS,
        Permission.VIEW_ANALYTICS, Permission.QUERY, Permission.SEARCH,
    ],
    Role.EDITOR: [
        Permission.UPLOAD_DOCUMENT, Permission.VIEW_DOCUMENT,
        Permission.QUERY, Permission.SEARCH,
    ],
    Role.VIEWER: [
        Permission.VIEW_DOCUMENT, Permission.QUERY, Permission.SEARCH,
    ],
}

def has_permission(role: str, permission: Permission) -> bool:
    role_enum = Role(role)
    return permission in PERMISSION_MATRIX.get(role_enum, [])
