from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class RBACMiddleware(BaseHTTPMiddleware):
    """Role checks are handled per route via dependencies; this is a placeholder."""
    async def dispatch(self, request: Request, call_next):
        return await call_next(request)
