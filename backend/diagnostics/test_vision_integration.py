#!/usr/bin/env python3
"""
Vision Integration Diagnostic for Nova Voice AI.

This script tests the screenshot and vision analysis pipeline:
1. Takes a screenshot using macOS screencapture
2. Sends it to OpenAI Vision API for analysis
3. Returns a summary of what's on the screen

Usage: python -m backend.diagnostics.test_vision_integration
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from backend.core.logger import get_logger
from backend.vision.vision_analyzer import analyze_screenshot

logger = get_logger(__name__)


def test_vision_analysis():
    """
    Test the complete vision analysis pipeline.

    Returns:
        bool: True if successful, False otherwise
    """
    logger.info("👁️ Testing vision analysis pipeline...")

    try:
        # Use default prompt
        result = analyze_screenshot()

        if result and not result.startswith("Cannot analyze") and not result.startswith("Error"):
            logger.info("✅ Vision analysis successful!")
            logger.info(f"📋 Screen summary: {result}")
            return True, result
        else:
            logger.error(f"❌ Vision analysis failed: {result}")
            return False, result

    except Exception as e:
        error_msg = f"Unexpected error during vision test: {str(e)}"
        logger.error(f"❌ {error_msg}")
        return False, error_msg


def test_custom_prompt():
    """
    Test vision analysis with a custom prompt.

    Returns:
        bool: True if successful, False otherwise
    """
    logger.info("🎯 Testing custom prompt analysis...")

    custom_prompt = "Describe what applications or windows are visible on my screen. List them clearly."

    try:
        result = analyze_screenshot(custom_prompt)

        if result and not result.startswith("Cannot analyze") and not result.startswith("Error"):
            logger.info("✅ Custom prompt analysis successful!")
            logger.info(f"📋 Custom analysis: {result}")
            return True, result
        else:
            logger.error(f"❌ Custom prompt analysis failed: {result}")
            return False, result

    except Exception as e:
        error_msg = f"Unexpected error during custom prompt test: {str(e)}"
        logger.error(f"❌ {error_msg}")
        return False, error_msg


def main():
    """Main diagnostic function."""
    print("👁️ Nova Voice AI - Vision Integration Diagnostic")
    print("=" * 50)

    success_count = 0
    total_tests = 2

    # Test 1: Basic vision analysis
    print("\n📸 TEST 1: Basic Vision Analysis")
    print("   (This will take a screenshot and analyze it)")
    success, result = test_vision_analysis()
    if success:
        success_count += 1
        print("   Status: ✅ PASSED")
        print(f"   Result: {result[:100]}{'...' if len(result) > 100 else ''}")
    else:
        print("   Status: ❌ FAILED")
        print(f"   Error: {result}")

    # Test 2: Custom prompt analysis
    print("\n🎯 TEST 2: Custom Prompt Analysis")
    print("   (Using a specific analysis prompt)")
    success, result = test_custom_prompt()
    if success:
        success_count += 1
        print("   Status: ✅ PASSED")
        print(f"   Result: {result[:100]}{'...' if len(result) > 100 else ''}")
    else:
        print("   Status: ❌ FAILED")
        print(f"   Error: {result}")

    # Summary
    print("\n" + "=" * 50)
    print(f"📊 RESULTS: {success_count}/{total_tests} tests passed")

    if success_count == total_tests:
        print("🎉 Vision integration is working perfectly!")
        print("\n💡 You can now use voice commands like:")
        print('   • "Nova, what\'s on my screen?"')
        print('   • "Describe what I\'m looking at"')
    else:
        print("❌ Some vision tests failed. Check the logs above for details.")
        print("\n🔧 Troubleshooting:")
        print("   • Make sure you have a valid OpenAI API key with Vision access")
        print("   • Ensure you're on macOS (screencapture command)")
        print("   • Check your internet connection")
        print("   • Verify the OpenAI API key has sufficient credits")

    print("\n🔍 Vision uses OpenAI's GPT-4o-mini model with image analysis.")
    print("📸 Screenshots are automatically cleaned up after analysis.")

    return 0 if success_count == total_tests else 1


if __name__ == "__main__":
    sys.exit(main())
