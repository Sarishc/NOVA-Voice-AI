"""
Speech processing API routes for Nova Voice AI.
"""

import tempfile
import os
import logging
from typing import Dict, Any

from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.core.config import settings
from backend.core.utils import is_offline_mode
from backend.core.logger import get_logger
from backend.voice.stt_offline import transcribe_audio as transcribe_offline
from backend.voice.stt_online import transcribe_audio_online as transcribe_online

router = APIRouter()
logger = get_logger(__name__)


@router.post("/transcribe")
async def transcribe_audio(audio_file: UploadFile = File(...)) -> Dict[str, str]:
    """
    Transcribe audio file to text.

    Uses offline or online transcription based on OFFLINE_MODE setting.

    Args:
        audio_file: Audio file to transcribe (wav, m4a, etc.)

    Returns:
        Dict containing transcribed text
    """
    try:
        # Validate file type
        if not audio_file.filename:
            raise HTTPException(status_code=400, detail="No file provided")

        # Check file extension
        allowed_extensions = {'.wav', '.m4a', '.mp3', '.flac', '.ogg'}
        file_ext = os.path.splitext(audio_file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"
            )

        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as temp_file:
            temp_file.write(await audio_file.read())
            temp_file_path = temp_file.name

        try:
            logger.info(f"Transcribing audio file: {audio_file.filename} (size: {os.path.getsize(temp_file_path)} bytes)")

            # Choose transcription method based on OFFLINE_MODE
            if is_offline_mode():
                logger.info("🎙️ Using offline transcription (faster-whisper)")
                text = transcribe_offline(temp_file_path)
            else:
                logger.info("☁️ Using online transcription (OpenAI Whisper API)")
                text = transcribe_online(temp_file_path)

            logger.info(f"Transcription completed: {len(text)} characters")

            return {"text": text}

        finally:
            # Clean up temporary file
            try:
                os.unlink(temp_file_path)
                logger.debug(f"Cleaned up temporary file: {temp_file_path}")
            except OSError as e:
                logger.warning(f"Failed to clean up temporary file {temp_file_path}: {e}")

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Transcription failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")


@router.post("/synthesize", response_model=Dict[str, Any])
async def synthesize_speech(text: str) -> Dict[str, Any]:
    """
    Convert text to speech.

    Args:
        text: Text to convert to speech

    Returns:
        Dict containing audio data or file path
    """
    # TODO: Implement text-to-speech synthesis
    # - Support different voices and languages
    # - Return audio file or streaming response
    # - Handle voice customization options
    return {"audio_url": "TODO: Implement TTS", "duration": 0.0}
