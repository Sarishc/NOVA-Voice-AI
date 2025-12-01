import os
import logging
from typing import Optional

from faster_whisper import WhisperModel

from backend.core.logger import get_logger
from backend.core.utils import get_default_language

logger = get_logger(__name__)

MODEL_SIZE = "small"  # you can change to tiny/base/medium/large later
_model: Optional[WhisperModel] = None

def get_model() -> WhisperModel:
    """
    Get or initialize the Whisper model.

    Returns:
        WhisperModel: Initialized model instance
    """
    global _model
    if _model is None:
        try:
            logger.info(f"🎯 Initializing Whisper model (size: {MODEL_SIZE})...")
            _model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
            logger.info("✅ Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"❌ Failed to load Whisper model: {e}")
            raise RuntimeError(f"Could not initialize Whisper model: {e}")
    return _model

def transcribe_audio(file_path: str) -> str:
    """
    Transcribe an audio file using local Whisper model.

    Args:
        file_path: Path to the audio file to transcribe

    Returns:
        str: Transcribed text
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Audio file not found: {file_path}")

        file_size = os.path.getsize(file_path)
        logger.info(f"🎵 Transcribing audio file: {file_path} ({file_size} bytes)")

        # Get the model
        model = get_model()

        # Get language setting
        language = get_default_language()
        logger.info(f"🎧 Using offline STT with language='{language}'")

        # Transcribe
        logger.debug("🎯 Running Whisper transcription...")
        segments, info = model.transcribe(
            file_path,
            language=language,
            task="transcribe",
            beam_size=5
        )

        # Collect text segments
        text_chunks = []
        for segment in segments:
            text_chunks.append(segment.text)

        transcription = " ".join(text_chunks).strip()

        # Log results
        logger.info(f"✅ Transcription completed: {len(transcription)} characters")
        logger.debug(f"Language detected: {info.language} (probability: {info.language_probability:.2f})")

        return transcription

    except Exception as e:
        logger.error(f"❌ Offline transcription failed: {e}")
        raise RuntimeError(f"Speech transcription failed: {str(e)}")
