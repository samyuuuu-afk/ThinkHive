from enum import Enum

class Role(str, Enum):
    SUPER_ADMIN = "super_admin"
    ORG_ADMIN = "org_admin"
    MANAGER = "manager"
    EDITOR = "editor"
    VIEWER = "viewer"
