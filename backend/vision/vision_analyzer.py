"""
Computer vision analysis for Nova Voice AI.
"""

import base64
import os
from typing import Dict, Any, List, Optional

import openai
from backend.core.config import settings
from backend.core.logger import get_logger

logger = get_logger(__name__)


def analyze_screenshot(description_prompt: str = "Summarize what's on my screen. Be concise but descriptive.") -> str:
    """
    Take a screenshot and analyze it using OpenAI Vision API.

    Args:
        description_prompt: Prompt to guide the vision analysis

    Returns:
        str: Summary of what's on the screen, or error message
    """
    try:
        # Import here to avoid circular imports
        from backend.vision.screenshot import take_screenshot

        logger.info("👁️ Starting vision analysis...")

        # Take screenshot
        screenshot_path = take_screenshot()

        # Check if screenshot was successful
        if not screenshot_path.startswith('/'):
            logger.error(f"❌ Screenshot failed: {screenshot_path}")
            return f"Cannot analyze screen: {screenshot_path}"

        logger.info(f"📊 Analyzing screenshot: {screenshot_path}")

        try:
            # Read and encode the image
            with open(screenshot_path, "rb") as image_file:
                base64_image = base64.b64encode(image_file.read()).decode('utf-8')

            logger.info("🔄 Sending image to OpenAI Vision API...")

            client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)

            response = client.chat.completions.create(
                model="gpt-4o-mini",  # Vision-capable model
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": description_prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=300
            )

            summary = response.choices[0].message.content
            result = summary.strip() if summary else "Could not analyze the screenshot."

            logger.info("✅ Vision analysis completed")
            logger.debug(f"Analysis result: {result[:100]}{'...' if len(result) > 100 else ''}")

            return result

        finally:
            # Clean up screenshot file
            try:
                if os.path.exists(screenshot_path):
                    os.unlink(screenshot_path)
                    logger.info(f"🧹 Cleaned up screenshot: {screenshot_path}")
            except Exception as e:
                logger.warning(f"Failed to clean up screenshot {screenshot_path}: {e}")

    except FileNotFoundError:
        error_msg = "Screenshot file not found."
        logger.error(f"❌ {error_msg}")
        return error_msg
    except Exception as e:
        error_msg = f"Error analyzing screenshot: {str(e)}"
        logger.error(f"❌ {error_msg}")
        return error_msg
