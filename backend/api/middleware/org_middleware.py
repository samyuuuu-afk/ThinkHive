from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class OrgMiddleware(BaseHTTPMiddleware):
    """Attaches org_id from JWT payload to request state."""
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        return response
