#!/usr/bin/env python3
"""
Nova Voice AI CLI - Voice-controlled AI assistant for macOS

This script records audio from your microphone, transcribes it to text,
sends it to the AI agent, and speaks the response.
"""

import sys
import time
import requests
from pathlib import Path

# Audio recording
import sounddevice as sd
import numpy as np

# TTS
sys.path.append('backend')
from backend.voice.tts import speak_text_mac

# Constants
FASTAPI_URL = "http://127.0.0.1:8000"
RECORD_DURATION = 5  # seconds
SAMPLE_RATE = 16000  # Hz
AUDIO_FILE = "/tmp/nova_input.wav"

def record_audio(duration=RECORD_DURATION, sample_rate=SAMPLE_RATE):
    """Record audio from microphone for specified duration."""
    print(f"🎙️  Recording for {duration} seconds... (speak now!)")

    # Record audio
    audio_data = sd.rec(int(duration * sample_rate),
                       samplerate=sample_rate,
                       channels=1,
                       dtype=np.int16)

    sd.wait()  # Wait for recording to finish

    print("✅ Recording complete!")

    # Save to WAV file
    import wave
    with wave.open(AUDIO_FILE, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16-bit
        wf.setframerate(sample_rate)
        wf.writeframes(audio_data.tobytes())

    return AUDIO_FILE

def transcribe_audio(audio_file):
    """Send audio file to speech transcription endpoint."""
    print("📝 Transcribing audio...")

    with open(audio_file, 'rb') as f:
        files = {'audio_file': ('audio.wav', f, 'audio/wav')}
        response = requests.post(f"{FASTAPI_URL}/speech/transcribe", files=files)

    if response.status_code == 200:
        result = response.json()
        text = result.get('text', '')
        print(f"🎯 You said: \"{text}\"")
        return text
    else:
        print(f"❌ Transcription failed: {response.status_code} - {response.text}")
        return None

def query_agent(text):
    """Send text to agent command endpoint."""
    print("🤖 Thinking...")

    data = {"text": text}
    response = requests.post(f"{FASTAPI_URL}/agent/command",
                           json=data,
                           headers={"Content-Type": "application/json"})

    if response.status_code == 200:
        result = response.json()
        reply = result.get('reply', '')
        print(f"💬 Nova: \"{reply}\"")
        return reply
    else:
        error_msg = f"Agent query failed: {response.status_code} - {response.text}"
        print(f"❌ {error_msg}")
        return error_msg

def main():
    """Main CLI loop."""
    print("🎉 Welcome to Nova Voice AI!")
    print("🎙️  Voice-controlled AI assistant")
    print("💡 Type 'q' to quit, or press Enter to start recording...")
    print("=" * 60)

    while True:
        try:
            user_input = input("\n🎤 Press Enter to speak (or 'q' to quit): ").strip().lower()

            if user_input == 'q':
                print("👋 Goodbye! Thanks for using Nova Voice AI!")
                break

            print("\n" + "=" * 40)
            print("🎙️  Starting voice interaction...")

            # Record audio
            audio_file = record_audio()

            # Transcribe audio to text
            transcribed_text = transcribe_audio(audio_file)

            if not transcribed_text:
                print("❌ Failed to transcribe audio, please try again.")
                continue

            # Skip very short transcriptions (likely noise)
            if len(transcribed_text.strip()) < 2:
                print("🤐 Audio too quiet or unclear, please try again.")
                continue

            print(f"📝 Recognized: \"{transcribed_text}\"")

            # Query the agent
            reply = query_agent(transcribed_text)

            if not reply:
                print("❌ No response from agent, please try again.")
                continue

            print(f"🤖 Nova says: \"{reply}\"")

            # Speak the response
            print("🔊 Speaking response...")
            speak_text_mac(reply)

            print("=" * 40)

        except KeyboardInterrupt:
            print("\n👋 Interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            print("Please try again.")
            continue

if __name__ == "__main__":
    main()
