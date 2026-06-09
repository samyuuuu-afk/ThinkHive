from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import auth, upload, query, search, summary, voice, admin, dashboard, document_tags
from api.middleware.auth_middleware import AuthMiddleware
from api.middleware.org_middleware import OrgMiddleware

app = FastAPI(title="KnowledgeAI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(OrgMiddleware)
app.add_middleware(AuthMiddleware)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])
app.include_router(query.router, prefix="/api/query", tags=["query"])
app.include_router(search.router, prefix="/api/search", tags=["search"])
app.include_router(summary.router, prefix="/api/summary", tags=["summary"])
app.include_router(voice.router, prefix="/api/voice", tags=["voice"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["dashboard"])
app.include_router(document_tags.router, prefix="/api/tags", tags=["tags"])

@app.get("/health")
async def health():
    return {"status": "ok"}
