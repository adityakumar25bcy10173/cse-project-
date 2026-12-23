# Python Voice Assistant — Jarvis

A beginner-friendly, voice-controlled desktop assistant built with Python. It demonstrates speech recognition, text-to-speech, browser automation, Wikipedia lookup, entertainment commands, and user-confirmed WhatsApp scheduling.

## Features

- Voice input through a microphone using SpeechRecognition.
- Spoken responses with pyttsx3.
- Time-based greetings and current-time announcements.
- YouTube playback and encoded Google/YouTube searches.
- Short Wikipedia summaries.
- Website opening with basic URL validation.
- Random jokes.
- WhatsApp message scheduling with phone-number validation and an explicit confirmation step.

## Requirements

- Python 3.10+
- A working microphone
- Speakers or headphones
- Google Speech Recognition network access
- WhatsApp Web/browser session for message scheduling

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the assistant:

```bash
python "jarvis part 2.py"
```

## Voice Commands

| Say | Action |
|---|---|
| `time` | Announces the current time |
| `play [song]` | Opens the song on YouTube |
| `tell me about [topic]` | Reads a short Wikipedia summary |
| `search [topic]` | Searches Wikipedia |
| `open website [domain]` | Opens a website |
| `whatsapp message` | Starts a confirmed message-scheduling flow |
| `joke` | Tells a random joke |
| `youtube search [query]` | Opens YouTube search results |
| `google search [query]` | Opens Google search results |
| `exit` / `goodbye` | Stops the assistant |

## WhatsApp Safety

The project does not store recipient phone numbers in source code. The recipient number is entered at runtime in international format (for example, `+911234567890`). Before WhatsApp Web is opened, the assistant displays the recipient, message, and scheduled time and requires the exact confirmation word `SEND`.

Only schedule messages to people who have agreed to receive them. The assistant relies on pywhatkit and WhatsApp Web; availability and scheduling behavior depend on your system and browser session.

## Limitations

- Speech recognition requires an internet connection.
- Microphone and PyAudio installation can vary by operating system.
- Website opening supports a simple domain/URL format; it is not a full browser automation engine.
- The assistant is a learning project, not a continuously running production voice agent.

## Author

Aditya Kumar · [GitHub](https://github.com/adityakumar25bcy10173)
