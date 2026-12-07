<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg" />
  <img src="docs/assets/banner-light.svg" width="100%" alt="NOVA Voice AI: a voice assistant that reads your day and acts on your Mac. Open source prototype for macOS. Architecture: offline faster-whisper speech recognition and macOS speech output, a FastAPI backend, an OpenAI function-calling agent with 5 tools, Google Calendar, Gmail and AppleScript integrations, and screen analysis with GPT-4o-mini." />
</picture>

**NOVA is a voice assistant for macOS. Ask "what's on my calendar today?", "any unread email?" or "what's on my screen?", and it answers out loud. Transcription runs on your own machine.**

| | |
| :-- | :-- |
| **Status** | Open-source prototype, macOS only. Not packaged or deployed |
| **Stack** | Python 3.11 · FastAPI · faster-whisper · OpenAI API (function calling, vision) · Google Calendar & Gmail APIs · AppleScript |
| **Tests** | 6 pytest tests in [`backend/tests`](backend/tests), plus manual diagnostics in [`backend/diagnostics`](backend/diagnostics) |
| **Docs** | [Full guide (previous README)](docs/reference/full-guide.md) |

## The problem

Voice assistants either send every word to the cloud, or can't reach the tools you actually use: your calendar, your inbox, the apps on your desktop. NOVA transcribes speech locally. It sends only the transcript to an LLM, and the LLM may act only through a small, fixed set of tools.

## What it does

- **Offline speech-to-text:** faster-whisper (`small`, CPU, int8) runs locally ([`voice/stt_offline.py`](backend/voice/stt_offline.py)). OpenAI `whisper-1` is an optional online path ([`stt_online.py`](backend/voice/stt_online.py)).
- **Spoken replies:** the macOS `say` command ([`voice/tts.py`](backend/voice/tts.py)).
- **Agent with function calling:** the model chooses between 5 tools ([`llm/agent.py`](backend/llm/agent.py)):

  | Tool | What it does | Code |
  | :-- | :-- | :-- |
  | `get_today_events` | Reads today's Google Calendar | [`tools_calendar.py`](backend/llm/tools_calendar.py) |
  | `create_calendar_event` | Creates a Google Calendar event | [`tools_calendar.py`](backend/llm/tools_calendar.py) |
  | `get_unread_emails` | Lists the latest unread Gmail messages | [`tools_email.py`](backend/llm/tools_email.py) |
  | `run_os_action` | One of a fixed set: open Zoom, Calendar, Spotify, Slack, Terminal or a URL | [`mac_shortcuts.py`](backend/integrations/mac_shortcuts.py) |
  | `analyze_screen` | Screenshot → GPT-4o-mini vision description | [`vision/`](backend/vision) |
- **CLI and API:** a push-to-talk CLI ([`nova_voice_cli.py`](nova_voice_cli.py)) on top of a FastAPI backend.

## Architecture

```mermaid
flowchart LR
  MIC["Microphone"] --> CLI["Voice CLI"]
  CLI -->|audio| STT["/speech/transcribe<br/>faster-whisper (local)"]
  CLI -->|text| AG["/agent/query<br/>OpenAI function calling"]
  AG --> CAL["Google Calendar"]
  AG --> GM["Gmail (read)"]
  AG --> OS["Named macOS actions<br/>(URLs not yet validated)"]
  AG --> VIS["Screenshot → GPT-4o-mini"]
  AG -->|reply| TTS["macOS say"]
```

## Engineering decisions

| Decision | Why | Trade-off |
| :-- | :-- | :-- |
| Local Whisper by default (`OFFLINE_MODE=true`) | Audio never leaves the machine | CPU transcription is slower than the API |
| A fixed set of named OS actions instead of free-form AppleScript | The model can open known apps, but it cannot run arbitrary scripts | New actions need code. The URL action passes its argument to macOS `open` without a scheme check, so it should be limited to http and https |
| Small, typed tool set | Fewer tools mean more reliable tool selection | Narrower assistant |
| `gpt-3.5-turbo` for the agent, `gpt-4o-mini` for vision | Cheap and fast for routing; vision only when asked | Older routing model |

## Quick start

Prerequisites: macOS, Python 3.11+, an OpenAI API key, and Google OAuth credentials for Calendar and Gmail (optional).

```bash
git clone https://github.com/Sarishc/NOVA-Voice-AI.git && cd NOVA-Voice-AI
./scripts/dev_setup.sh          # creates .venv and installs backend/requirements.txt
cp .env.example .env            # set OPENAI_API_KEY (and Google paths if used)
./start_nova.sh                 # starts the API and the voice CLI
```

Or run the pieces yourself: `./scripts/run_backend.sh`, then `./scripts/run_cli.sh`.

### Configuration

| Variable | Purpose |
| :-- | :-- |
| `OPENAI_API_KEY` | Agent, vision, and online transcription |
| `OFFLINE_MODE` | `true` (default) uses local Whisper |
| `GOOGLE_CREDENTIALS_PATH`, `CALENDAR_TOKEN_PATH`, `GMAIL_TOKEN_PATH` | Google OAuth client and token files |
| `DEFAULT_LANGUAGE` | Transcription language |

## API

| Method | Path | What it does |
| :-- | :-- | :-- |
| `POST` | `/speech/transcribe` | Audio → text |
| `POST` | `/speech/synthesize` | Text → speech |
| `POST` | `/agent/query` | Natural-language request → tool calls → answer |
| `POST` | `/agent/command` | Direct command |
| `GET` | `/agent/capabilities` | Available tools |
| `GET` | `/ping` | Liveness |

## Testing

```bash
source .venv/bin/activate
pytest backend/tests                                     # 6 tests
python backend/diagnostics/health_check.py               # environment and integration checks
python backend/diagnostics/test_offline_stt.py           # local Whisper
```

The diagnostics scripts exercise real integrations (microphone, Google APIs, macOS automation). They are run by hand, not in CI.

## Security considerations

- Audio is transcribed locally by default; transcripts and screenshots sent for analysis go to OpenAI.
- `analyze_screen` captures your whole screen. It runs only when you ask for it.
- `open_url` opens any URL the model provides. Treat spoken links with care.
- Google OAuth client and token files (`gmail_token.json`, `calendar_token.json`, `google_credentials.json`) and `.env` are git-ignored.

## Known limitations

- macOS only (`say`, `open`, `osascript`).
- Gmail is read-only. Sending, searching and marking email, and updating or deleting calendar events, are placeholders that return `sent: false` / `success: false`.
- There is no wake word; you start each request from the CLI.
- No CI.
