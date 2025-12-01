"""
Utility functions for Nova Voice AI.
"""

from backend.core.config import settings


def is_offline_mode() -> bool:
    """
    Check if the system is in offline mode.

    Returns:
        bool: True if offline mode is enabled
    """
    return settings.OFFLINE_MODE


def get_default_language() -> str:
    """
    Get the default language for speech recognition and responses.

    Returns:
        str: Language code (default: "en" for English)
    """
    return getattr(settings, "DEFAULT_LANGUAGE", "en")
