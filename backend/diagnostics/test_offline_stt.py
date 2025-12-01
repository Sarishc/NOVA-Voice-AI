#!/usr/bin/env python3
"""
Offline STT Diagnostic Script for Nova Voice AI.

This script tests the offline Whisper speech-to-text pipeline by:
1. Recording 5 seconds of audio from the microphone
2. Saving it as a WAV file
3. Transcribing it using local Whisper model
4. Printing the results

Usage: python -m backend.diagnostics.test_offline_stt
"""

import sys
import os
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

import sounddevice as sd
import numpy as np

from backend.core.logger import get_logger
from backend.voice.stt_offline import transcribe_audio

logger = get_logger(__name__)

# Audio recording parameters
SAMPLE_RATE = 16000  # Hz - optimal for Whisper
DURATION = 5  # seconds
CHANNELS = 1  # mono
AUDIO_FILE = "/tmp/nova_offline_test.wav"


def record_audio_test(duration=DURATION, sample_rate=SAMPLE_RATE):
    """
    Record audio from microphone for testing.

    Args:
        duration: Recording duration in seconds
        sample_rate: Sample rate in Hz

    Returns:
        str: Path to recorded audio file
    """
    logger.info(f"🎙️ Recording {duration} seconds of audio at {sample_rate}Hz...")

    try:
        # Record audio
        audio_data = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=CHANNELS,
            dtype=np.int16
        )

        # Wait for recording to complete
        sd.wait()
        logger.info("✅ Audio recording completed")

        # Save as WAV file
        import wave
        with wave.open(AUDIO_FILE, 'wb') as wf:
            wf.setnchannels(CHANNELS)
            wf.setsampwidth(2)  # 16-bit
            wf.setframerate(sample_rate)
            wf.writeframes(audio_data.tobytes())

        file_size = os.path.getsize(AUDIO_FILE)
        logger.info(f"✅ Audio saved to {AUDIO_FILE} ({file_size} bytes)")

        return AUDIO_FILE

    except Exception as e:
        logger.error(f"❌ Audio recording failed: {e}")
        raise


def test_offline_transcription(audio_file):
    """
    Test offline transcription using Whisper.

    Args:
        audio_file: Path to audio file to transcribe

    Returns:
        str: Transcribed text
    """
    logger.info("🔍 Starting offline transcription...")

    try:
        # Call the offline transcription function
        transcription = transcribe_audio(audio_file)

        if transcription and transcription.strip():
            logger.info(f"✅ Transcription successful: '{transcription}'")
            return transcription
        else:
            logger.warning("⚠️ Transcription returned empty result")
            return ""

    except Exception as e:
        logger.error(f"❌ Transcription failed: {e}")
        raise


def cleanup_audio_file(file_path):
    """Clean up the test audio file."""
    try:
        if os.path.exists(file_path):
            os.unlink(file_path)
            logger.info(f"🧹 Cleaned up test file: {file_path}")
    except Exception as e:
        logger.warning(f"Failed to clean up {file_path}: {e}")


def main():
    """Main diagnostic function."""
    print("🔊 Nova Voice AI - Offline STT Diagnostic")
    print("=" * 50)

    # Quick mode check
    from backend.core.utils import is_offline_mode
    print(f"📋 Current mode: {'OFFLINE' if is_offline_mode() else 'ONLINE'}")

    audio_file = None

    try:
        # Step 1: Record audio
        print("\n🎙️ STEP 1: Recording Audio (5 seconds)")
        print("💡 Speak clearly or the transcription may be empty...")
        audio_file = record_audio_test()

        # Step 2: Test transcription
        print("\n📝 STEP 2: Testing Offline Transcription")
        print("⏳ This may take 10-30 seconds for the first run...")
        transcription = test_offline_transcription(audio_file)

        # Step 3: Results
        print("\n📋 RESULTS:")
        print(f"  Audio File: {audio_file}")
        print(f"  Transcription: '{transcription}'")

        if transcription and len(transcription.strip()) > 0:
            print("  Status: ✅ SUCCESS")
            print("\n🎉 Offline STT is working correctly!")
            return 0
        else:
            print("  Status: ⚠️ NO SPEECH DETECTED")
            print("\n💡 This is normal if you didn't speak during recording.")
            print("💡 Try running again and speak clearly into the microphone.")
            return 1

    except KeyboardInterrupt:
        print("\n⏹️  Diagnostic interrupted by user")
        return 130
    except Exception as e:
        print(f"\n❌ Diagnostic failed: {e}")
        import traceback
        traceback.print_exc()
        return 1
    finally:
        # Clean up
        if audio_file:
            cleanup_audio_file(audio_file)


if __name__ == "__main__":
    sys.exit(main())
