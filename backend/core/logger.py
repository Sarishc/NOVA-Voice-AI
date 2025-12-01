"""
Logging configuration for Nova Voice AI.
"""

import logging
import sys
from typing import Optional


def get_logger(name: str | None = None) -> logging.Logger:
    """
    Get or create a configured logger.

    Args:
        name: Logger name (optional, defaults to "nova_voice_ai")

    Returns:
        logging.Logger: Configured logger instance
    """
    logger_name = name or "nova_voice_ai"
    logger = logging.getLogger(logger_name)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    # Set logging level to DEBUG by default as specified
    logger.setLevel(logging.DEBUG)

    # Create console handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.DEBUG)

    # Create formatter with timestamp, level, module, message
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)

    return logger


# Global logger instance
logger = get_logger()
