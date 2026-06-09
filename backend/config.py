import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "KnowledgeAI"
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "knowledgeai")

QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))
QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION", "knowledge_chunks")

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
LLM_MODEL = os.getenv("LLM_MODEL", "claude-sonnet-4-20250514")

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-large")
EMBEDDING_DIM = 1024

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "/tmp/uploads")

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "50"))

TAG_ACTIVE_DAYS = 7
TAG_UNUSED_DAYS = 30
TAG_LEAST_USED_COUNT = 3
TAG_FREQUENTLY_USED_COUNT = 20
TAG_NEW_DAYS = 7
TAG_RECENT_DAYS = 30
TAG_OLD_DAYS = 90
TAG_OUTDATED_DAYS = 180
TAG_FRESH_DAYS = 30
TAG_STALE_DAYS = 60

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
