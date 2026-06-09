"""
Google Meet ingestion stub.
In production, connect to Google Meet API or import VTT/SRT transcript files.
"""
from core.voice.transcriber import transcribe_audio

async def ingest_meeting_recording(file_path: str, org_id: str, meeting_title: str) -> str:
    transcript = await transcribe_audio(file_path)
    return transcript
