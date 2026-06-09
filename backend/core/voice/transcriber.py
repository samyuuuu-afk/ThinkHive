import whisper

_model = None

def _get_model():
    global _model
    if _model is None:
        _model = whisper.load_model("base")
    return _model

async def transcribe_audio(file_path: str) -> str:
    model = _get_model()
    result = model.transcribe(file_path)
    return result.get("text", "").strip()
