import openai
from pathlib import Path

from backend.core.config import settings
from backend.core.logger import get_logger
from backend.core.utils import get_default_language

logger = get_logger(__name__)

def transcribe_audio_online(file_path: str) -> str:
    """
    Transcribe audio using OpenAI Whisper API.

    Args:
        file_path: Path to the audio file to transcribe

    Returns:
        str: Transcribed text
    """
    # Get language setting
    language = get_default_language()
    logger.info(f"🎧 Using online STT with language='{language}'")

    client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)

    with open(file_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
            language=language,
        )
    return transcription.text.strip()
