from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from api.dependencies.get_current_user import get_current_user
from core.voice.transcriber import transcribe_audio
from core.rag.rag_pipeline import run_rag
import tempfile, shutil, os

router = APIRouter()

@router.post("/query")
async def voice_query(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user),
):
    suffix = os.path.splitext(file.filename)[-1] or ".wav"
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name
    try:
        text = await transcribe_audio(tmp_path)
        result = await run_rag(text, current_user["org_id"])
        return {"transcribed": text, **result}
    finally:
        os.unlink(tmp_path)
