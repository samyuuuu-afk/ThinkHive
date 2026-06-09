from qdrant_client import QdrantClient as _QdrantClient
from qdrant_client.models import Distance, VectorParams
from config import QDRANT_HOST, QDRANT_PORT, QDRANT_COLLECTION, EMBEDDING_DIM

_client: _QdrantClient = None

def get_qdrant() -> _QdrantClient:
    global _client
    if _client is None:
        _client = _QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
        _ensure_collection(_client)
    return _client

def _ensure_collection(client: _QdrantClient):
    existing = [c.name for c in client.get_collections().collections]
    if QDRANT_COLLECTION not in existing:
        client.create_collection(
            collection_name=QDRANT_COLLECTION,
            vectors_config=VectorParams(size=EMBEDDING_DIM, distance=Distance.COSINE),
        )
