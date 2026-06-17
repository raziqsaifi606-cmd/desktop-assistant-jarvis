# Documentation - Desktop Assistant (JARVIS)

## 1. Objective

Build a Python-based personal assistant that can understand simple
typed commands and respond helpfully, similar in spirit to voice
assistants like JARVIS or Siri, but implemented as a lightweight,
dependency-free CLI tool.

## 2. How It Works (Logic Flow)

1. The program enters a loop, repeatedly prompting the user with
   `You:` and reading their typed input.
2. `process_command()` lowercases the input and checks it against a
   series of keyword rules (e.g. contains "time", starts with "open",
   starts with "calculate") to decide which handler function to call.
3. Each handler (`tell_time`, `tell_date`, `open_website`, `do_math`,
   `save_note`, `show_notes`) performs its task and returns a text
   reply.
4. `speak()` prints the reply to the screen, and — if the optional
   `pyttsx3` library is detected at startup — also converts the text
   reply to speech audio.
5. Typing `exit`, `quit`, `bye`, or `stop` ends the session.

## 3. Key Design Decisions

- **Text-first design**: Unlike many "Jarvis" tutorials that require
  a working microphone and speech-recognition setup (which can fail
  due to missing hardware or drivers), this assistant works reliably
  everywhere by defaulting to typed text, while still supporting
  voice output as an enhancement when available.
- **Safe calculator**: The `do_math()` function whitelists only
  numeric and operator characters before evaluating an expression, to
  avoid the security risks of running arbitrary user input through
  Python's `eval()`.
- **Persistent notes**: Notes are appended to a local text file so
  they survive between separate runs of the program.

## 4. Possible Future Improvements

- Add real speech-to-text input using the `speech_recognition` library
  and a microphone
- Add weather lookups by integrating the Weather App (CLI) project
- Add reminders/alarms using the `schedule` library
- Package as a system tray application for one-click launch

## 5. Testing Performed

The assistant was tested with a scripted sequence of commands
covering every feature: greeting, time, date, calculation, note
saving/retrieval, joke-telling, and exit. All commands produced the
correct expected response, and the assistant exited cleanly on the
`exit` command.
