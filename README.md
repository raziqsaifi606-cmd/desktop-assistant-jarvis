# Desktop Assistant (JARVIS)

**Intern ID:** CITS4010
**Intern Name:** Raziq Saifi
**Internship Duration:** 4 Weeks
**Project Name:** Desktop Assistant (JARVIS)
**Domain:** Python Programming

## Project Scope

A personal desktop assistant, inspired by JARVIS, that understands
typed natural-language commands and responds conversationally. It can
tell the time and date, open common websites, perform quick
calculations, save and retrieve notes, and tell jokes. The assistant
runs in **text mode by default** (works on any machine, no
microphone/speaker required), with **optional voice output** that
automatically activates if the `pyttsx3` library is installed on the
user's machine.

## Features

- Conversational command interface (type naturally, e.g. "what's the time")
- Tells current time and date
- Opens websites (Google, YouTube, GitHub, Wikipedia) in the browser
- Built-in safe calculator (`calculate 12 + 8 * 2`)
- Save and retrieve personal notes (`note buy milk`, `show notes`)
- Tells random programming jokes
- Optional text-to-speech voice replies (auto-detected, no setup needed)
- `help` command lists all available commands

## Tech Stack

- Python 3
- Built-in modules: `datetime`, `webbrowser`, `random`
- Optional: `pyttsx3` (for voice output, install with `pip install pyttsx3`)

## Folder Structure

```
03_Desktop_Assistant_Jarvis/
├── jarvis.py                   # main script
├── README.md                   # this file
├── documentation.md            # detailed documentation
└── screenshots/
    └── jarvis_conversation.png # sample conversation
```

## How to Run

```bash
python3 jarvis.py
```

Then simply type commands, for example:

```
You: what's the time
You: calculate 25 * 4
You: note finish the project report
You: show notes
You: tell me a joke
You: exit
```

## Sample Output

See `screenshots/jarvis_conversation.png` for a sample conversation.

## Deliverables Included

- [x] Source Code (`jarvis.py`)
- [x] README File
- [x] Screenshots / Output Images
- [x] Documentation (`documentation.md`)

## Author

**Raziq Saifi** | Intern ID: CITS4010 | Python Programming Internship
