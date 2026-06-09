from enum import Enum

class Permission(str, Enum):
    # Documents
    UPLOAD_DOCUMENT = "upload_document"
    DELETE_DOCUMENT = "delete_document"
    VIEW_DOCUMENT = "view_document"
    VERIFY_DOCUMENT = "verify_document"
    EXPIRE_DOCUMENT = "expire_document"
    # Tags
    MANAGE_TAGS = "manage_tags"
    # Users
    INVITE_USER = "invite_user"
    MANAGE_USERS = "manage_users"
    # Org
    MANAGE_ORG = "manage_org"
    VIEW_ANALYTICS = "view_analytics"
    # Query
    QUERY = "query"
    SEARCH = "search"
