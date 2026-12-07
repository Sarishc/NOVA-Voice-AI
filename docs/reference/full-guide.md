# Nova Voice AI

A fully functional voice-controlled personal assistant built with Python, featuring offline/online speech processing, AI agent with tool calling, and integrations with Google Calendar, Gmail, and macOS automation.

## Features

- 🎙️ **Voice Input**: Real-time speech recognition (offline + online)
- 🧠 **AI Agent**: GPT-4 powered agent with function/tool calling
- 🔊 **Voice Output**: macOS Text-to-Speech integration
- 📅 **Calendar Integration**: View and create Google Calendar events
- 📧 **Email Integration**: Read Gmail messages
- 🖥️ **macOS Automation**: Launch apps, open URLs, run AppleScripts
- 👁️ **Vision Analysis**: Screenshot and AI-powered screen analysis
- 🔄 **Offline/Online Modes**: Switch between local and cloud processing

## Quickstart: How to Run Nova Voice AI

Get Nova Voice AI up and running in 5 minutes! 🎉

### Prerequisites

- **macOS** 12.0+ (required for native TTS and automation)
- **Python** 3.11+ installed
- **OpenAI API key** (for AI features and online STT)

### 1. Clone & Setup Environment

```bash
# Clone the repository
git clone <your-repo-url>
cd nova-voice-ai

# Run the setup script (creates venv + installs deps)
./scripts/dev_setup.sh
```

> **Note**: If you add new dependencies to `backend/requirements.txt`, re-run `./scripts/dev_setup.sh` to reinstall requirements in the virtual environment.

### 2. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here

# Optional: Configure Google APIs for Calendar/Gmail integration
# GOOGLE_CREDENTIALS_PATH=./google_credentials.json
```

### 3. Start Nova Voice AI

**Option A: One-Command Launch (Recommended)**

```bash
# Start everything with one command
./start_nova.sh
```

This automatically:
- Starts the backend server in the background
- Waits for it to initialize
- Launches the voice CLI interface

**Option B: Manual Two-Terminal Setup**

```bash
# Terminal 1: Start the FastAPI server
./scripts/run_backend.sh

# Terminal 2: Start the voice CLI
./scripts/run_cli.sh
```

The server will start at: http://127.0.0.1:8000  
API docs available at: http://127.0.0.1:8000/docs

### 5. Talk to Nova!

🎤 **Try these commands:**
- "What's on my calendar today?"
- "Open Zoom for me"
- "Check my emails"
- "What's on my screen?"
- "Open Google.com"

🛑 **To quit:** Type `q` and press Enter

### Optional: Test Individual Features

```bash
# Test offline speech-to-text
PYTHONPATH=. python -m backend.diagnostics.test_offline_stt

# Test macOS automation
PYTHONPATH=. python -m backend.diagnostics.test_mac_automation

# Test vision features
PYTHONPATH=. python -m backend.diagnostics.test_vision_integration

# Test Google Calendar (requires setup)
PYTHONPATH=. python -m backend.diagnostics.test_calendar_integration
```

## One-Command Launcher (macOS)

For the fastest way to start Nova Voice AI, use the `start_nova.sh` master launcher script. This single command handles everything:

- **Activates the virtual environment** (`.venv`)
- **Starts the backend server** in the background
- **Launches the Nova Voice CLI** in the foreground

### Usage

```bash
cd /Users/sarish/Downloads/Projects/NOVA-Voice-AI

# Make executable (first time only)
chmod +x start_nova.sh

# Launch Nova Voice AI
./start_nova.sh
```

### What Happens

1. **Backend starts in background**: The FastAPI server launches automatically and runs in the background. You'll see startup logs, and the server will be available at http://127.0.0.1:8000

2. **CLI starts in foreground**: After a brief initialization period, the voice interface appears with prompts like:
   ```
   🎤 Press Enter to speak (or 'q' to quit):
   ```

3. **Ready to use**: Simply press Enter to start recording, speak your command, and Nova will respond!

### Requirements

- The script assumes the project is located at `/Users/sarish/Downloads/Projects/NOVA-Voice-AI`
- The virtual environment (`.venv`) must already exist (run `./scripts/dev_setup.sh` first if needed)
- Your `.env` file must be configured with API keys

### Stopping Nova

- **Stop CLI**: Press `Ctrl+C` or type `q` and press Enter
- **Stop Backend**: The backend continues running after CLI exits. The script will display the backend process ID (PID) when it starts, or you can find it with: `ps aux | grep uvicorn`

## Architecture

```
nova-voice-ai/
├── backend/                    # FastAPI backend
│   ├── api/                   # REST API endpoints
│   ├── core/                  # Configuration & logging
│   ├── voice/                 # Speech processing
│   ├── llm/                   # AI agent & tools
│   ├── integrations/          # External service integrations
│   └── vision/                # Screenshot & vision analysis
├── nova_voice_cli.py          # Voice CLI interface
├── .env.example               # Environment variables template
└── requirements.txt           # Python dependencies
```

## Quick Start

### 1. Setup Python Environment

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r backend/requirements.txt
```

### 2. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your API keys and paths
nano .env
```

### 3. Setup Google APIs (Optional)

#### Google Calendar Setup

For Calendar integration:

1. **Create Google Cloud Project**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one

2. **Enable Google Calendar API**
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Calendar API" and enable it

3. **Create OAuth 2.0 Credentials**
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth 2.0 Client IDs"
   - Choose "Desktop application"
   - Download the JSON file and save as `./google_credentials.json`

4. **Test the Integration**
   ```bash
   # Run the calendar diagnostic (will trigger OAuth flow)
   PYTHONPATH=. python -m backend.diagnostics.test_calendar_integration
   ```

5. **Approve OAuth Permissions**
   - A browser window will open for Google authentication
   - Grant calendar permissions when prompted
   - The token will be saved automatically for future use

6. **Verify Setup**
   - Check that `calendar_token.json` was created
   - Verify a test event appears in your Google Calendar
   - Test with voice commands like "What are my events today?"

#### Gmail Setup (Similar Process)

For Gmail integration:

1. **Enable Gmail API** in Google Cloud Console
2. **Create OAuth credentials** (same as Calendar)
3. **Run Gmail diagnostic** (when implemented)
4. **Test with commands** like "Check my emails"

#### macOS Automation Setup

Nova Voice AI includes macOS automation capabilities:

1. **Test Automation Features**
   ```bash
   # Run the macOS automation diagnostic
   PYTHONPATH=. python -m backend.diagnostics.test_mac_automation
   ```

2. **What Gets Tested**
   - Opening applications (Calendar, Zoom, Calculator)
   - Opening URLs in default browser
   - Running AppleScript commands
   - Tool function integration

3. **Expected Results**
   - Calendar application opens
   - Zoom opens (if installed)
   - Browser opens to Google and example.com
   - Calculator application opens
   - Optional dialog box appears

4. **Voice Commands**
   - "Open my calendar"
   - "Start Zoom"
   - "Go to Google.com"
   - "Open calculator"

#### Vision (Screenshot & Analysis)

Nova Voice AI includes AI-powered screen analysis using OpenAI Vision:

1. **Requirements**
   - Valid OpenAI API key with Vision API access
   - macOS (for `screencapture` command)

2. **Test Vision Features**
   ```bash
   # Test complete vision pipeline
   PYTHONPATH=. python -m backend.diagnostics.test_vision_integration
   ```

3. **What Gets Tested**
   - Screenshot capture using macOS `screencapture`
   - Image encoding and OpenAI Vision API call
   - AI analysis of screen content
   - Automatic cleanup of temporary files

4. **Voice Commands**
   - "What's on my screen?"
   - "Describe what I'm looking at"
   - "Analyze my current screen"

### 4. Run the Backend

```bash
# Start FastAPI server
cd backend
uvicorn api.main:app --reload
```

Server will be available at: http://127.0.0.1:8000

### 5. Run Voice CLI

In a new terminal:

```bash
# Activate environment
source .venv/bin/activate

# Run voice interface
python3 nova_voice_cli.py
```

The CLI will:
- Prompt you to press Enter to start recording
- Record 5 seconds of audio from your microphone
- Transcribe the audio to text using the backend
- Send the text to the AI agent for processing
- Speak the response using macOS TTS
- Repeat the process until you type 'q' to quit

## Usage

1. **Start the backend** (Step 4 above)
2. **Run the CLI** (Step 5 above)
3. **Press Enter** to start recording (5 seconds)
4. **Speak your command** (e.g., "What's on my calendar today?")
5. **Listen to the response**

### Voice Commands

- **Calendar**: "What's on my calendar today?", "Schedule a meeting tomorrow at 3pm"
- **Email**: "Check my unread emails", "Do I have any new messages?"
- **Apps**: "Open Zoom", "Launch Calendar", "Open Slack"
- **Web**: "Open Google.com", "Go to calendar.google.com"
- **System**: "Take a screenshot and analyze my screen"

## API Endpoints

- `GET /ping` - Health check
- `POST /speech/transcribe` - Speech-to-text transcription
- `POST /agent/command` - AI agent interaction

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `GOOGLE_CREDENTIALS_PATH` | Google credentials JSON path | `./google_credentials.json` |
| `OFFLINE_MODE` | Use offline STT (`true`) or online (`false`) | `true` |
| `GMAIL_TOKEN_PATH` | Gmail OAuth token storage | `./gmail_token.json` |
| `CALENDAR_TOKEN_PATH` | Calendar OAuth token storage | `./calendar_token.json` |

### Offline vs Online Mode

- **Offline Mode** (`OFFLINE_MODE=true`): Uses local Whisper model (faster-whisper)
  - Pros: Private, no API costs, works without internet
  - Cons: Slower initial load, less accurate

- **Online Mode** (`OFFLINE_MODE=false`): Uses OpenAI Whisper API
  - Pros: Higher accuracy, faster processing
  - Cons: Requires API key, internet connection, costs

### Switching Between Modes

To switch between offline and online modes:

1. **Edit your `.env` file:**
   ```bash
   # For offline mode (local Whisper)
   OFFLINE_MODE=true

   # For online mode (OpenAI API)
   OFFLINE_MODE=false
   ```

2. **Restart the backend server** after changing the mode.

3. **Test the current mode:**
   ```bash
   # Test offline transcription
   PYTHONPATH=. python -m backend.diagnostics.test_offline_stt

   # Test API endpoints
   PYTHONPATH=. python -m backend.diagnostics.health_check
   ```

## Development

### Project Structure

```
backend/
├── api/                    # FastAPI routes
│   ├── main.py            # App initialization
│   ├── routes_speech.py   # Speech endpoints
│   └── routes_agent.py    # Agent endpoints
├── core/                   # Core utilities
│   ├── config.py          # Settings management
│   └── logger.py          # Logging configuration
├── voice/                  # Speech processing
│   ├── stt_offline.py     # Local Whisper
│   ├── stt_online.py      # OpenAI Whisper
│   └── tts.py             # macOS TTS
├── llm/                    # AI components
│   ├── agent.py           # GPT-4 agent with tools
│   ├── tools_calendar.py  # Calendar tools
│   ├── tools_email.py     # Email tools
│   └── tools_os.py        # OS automation tools
├── integrations/           # External services
│   ├── calendar_service.py # Google Calendar
│   ├── gmail_service.py    # Gmail API
│   └── mac_shortcuts.py    # macOS automation
└── vision/                 # Computer vision
    ├── screenshot.py       # Screen capture
    └── vision_analyzer.py  # AI vision analysis
```

## Requirements

- **Python**: 3.11+
- **macOS**: 12.0+ (for `say` command and `screencapture`)
- **OpenAI API Key**: For online features and agent
- **Google Cloud Project**: For Calendar/Gmail integration (optional)

## Troubleshooting

### Common Issues

1. **"screencapture command not found"**
   - Vision features require macOS
   - Run on macOS or disable vision features

2. **"OpenAI API quota exceeded"**
   - Check your OpenAI billing/usage
   - Switch to offline mode: `OFFLINE_MODE=true`
   - Test offline mode: `PYTHONPATH=. python -m backend.diagnostics.test_offline_stt`

3. **"Google API not enabled"**
   - Enable Calendar/Gmail APIs in Google Cloud Console
   - Re-download credentials JSON
   - Run calendar diagnostic: `PYTHONPATH=. python -m backend.diagnostics.test_calendar_integration`

4. **Microphone permissions (macOS)**
   - First CLI run may require microphone access
   - Grant permissions in System Settings > Privacy & Security > Microphone

5. **Backend not running**
   - Make sure FastAPI server is running: `uvicorn backend.api.main:app --reload`
   - Check if port 8000 is available
   - Verify backend is accessible: `curl http://127.0.0.1:8000/ping`

6. **Audio recording fails**
   - Check microphone is connected and enabled
   - Try different microphone in Sound Settings
   - Ensure no other applications are using the microphone

4. **Microphone permissions**
   - First CLI run may require microphone access
   - Grant permissions in macOS System Settings

### Logs

Check logs in terminal output. The app uses structured logging with timestamps and module names.

## Testing

### Automated Tests

Run the test suite to verify functionality:

```bash
# Run all tests (from project root)
PYTHONPATH=. python -m pytest backend/tests/ -v

# Run with coverage
PYTHONPATH=. python -m pytest backend/tests/ --cov=backend
```

### Health Check

Run a quick health check to verify system status:

```bash
# From project root
PYTHONPATH=. python -m backend.diagnostics.health_check
```

### Offline STT Diagnostic

Test the offline Whisper speech-to-text pipeline:

```bash
# Test offline transcription with microphone recording
PYTHONPATH=. python -m backend.diagnostics.test_offline_stt
```

### Google Calendar Diagnostic

Test Google Calendar OAuth flow and API integration:

```bash
# Test calendar authentication and functionality
PYTHONPATH=. python -m backend.diagnostics.test_calendar_integration
```

### Gmail Integration Diagnostic

Test Gmail OAuth flow and API integration:

```bash
# Test Gmail authentication and email fetching
PYTHONPATH=. python -m backend.diagnostics.test_gmail_integration
```

### macOS Automation Diagnostic

Test macOS automation features (app opening, URL opening, AppleScript):

```bash
# Test macOS automation capabilities
PYTHONPATH=. python -m backend.diagnostics.test_mac_automation
```

### Vision Integration Diagnostic

Test screenshot capture and AI vision analysis:

```bash
# Test vision features (screenshot + OpenAI Vision analysis)
PYTHONPATH=. python -m backend.diagnostics.test_vision_integration
```

### Test Isolation

**Tests are fully mocked and do not call real OpenAI, Gmail, or Google Calendar APIs.** They are smoke tests for wiring and endpoints, ensuring the system is properly connected without requiring external credentials or network access.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational and personal use. Check individual component licenses (OpenAI, Google APIs, etc.).
