"""
Automated smoke tests for Nova Voice AI.

These tests are fully isolated from live APIs using mocks.
They are smoke tests for wiring and endpoints, not integration tests.
We mock OpenAI/Google services here so tests do not call live APIs.
"""

import pytest
from unittest.mock import patch, MagicMock, AsyncMock
from io import BytesIO

from fastapi.testclient import TestClient

from backend.api.main import app
from backend.core.config import settings


class TestNovaVoiceAI:
    """Smoke tests for Nova Voice AI components."""

    def setup_method(self):
        """Set up test client."""
        self.client = TestClient(app)

    def test_ping_works(self):
        """Test that the ping endpoint returns correct response."""
        response = self.client.get("/ping")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    @patch('backend.api.routes_agent.run_agent')
    def test_agent_command_endpoint_exists(self, mock_run_agent):
        """Test that agent command endpoint accepts requests and returns proper structure."""
        # Mock the high-level run_agent function to avoid OpenAI calls
        mock_run_agent.return_value = "Mock reply from Nova Voice AI"

        # Test the endpoint
        response = self.client.post(
            "/agent/command",
            json={"text": "Hello Nova"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "reply" in data
        assert isinstance(data["reply"], str)
        assert data["reply"] == "Mock reply from Nova Voice AI"

    @patch('backend.api.routes_speech.transcribe_offline')
    @patch('backend.api.routes_speech.transcribe_online')
    def test_speech_transcribe_endpoint_exists(self, mock_online, mock_offline):
        """Test that speech transcription endpoint accepts audio files."""
        # Mock both transcription functions at the routes level
        mock_offline.return_value = "test transcription"
        mock_online.return_value = "test transcription"

        # Create a dummy audio file
        dummy_audio = BytesIO(b"fake audio data")
        dummy_audio.name = "test.wav"

        # Set offline mode to True for this test
        with patch.object(settings, 'OFFLINE_MODE', True):
            response = self.client.post(
                "/speech/transcribe",
                files={"audio_file": ("test.wav", dummy_audio, "audio/wav")}
            )

        assert response.status_code == 200
        data = response.json()
        assert "text" in data
        assert data["text"] == "test transcription"

    def test_speech_transcribe_validates_file_type(self):
        """Test that speech endpoint rejects invalid file types."""
        # Try to upload a text file
        dummy_file = BytesIO(b"not audio data")
        dummy_file.name = "test.txt"

        response = self.client.post(
            "/speech/transcribe",
            files={"audio_file": ("test.txt", dummy_file, "text/plain")}
        )

        assert response.status_code == 400
        assert "Unsupported file type" in response.json()["detail"]

    def test_agent_command_validates_input(self):
        """Test that agent endpoint validates input."""
        # Test empty text
        response = self.client.post("/agent/command", json={"text": ""})
        assert response.status_code == 400

        # Test missing text field
        response = self.client.post("/agent/command", json={})
        assert response.status_code == 422  # Pydantic validation error

    def test_speech_transcribe_requires_file(self):
        """Test that speech endpoint requires audio file."""
        response = self.client.post("/speech/transcribe")
        assert response.status_code == 422  # Missing required field
