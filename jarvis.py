"""
=====================================================================
 PROJECT       : Desktop Assistant (JARVIS)
 INTERN ID     : CITS4010
 INTERN NAME   : Raziq Saifi
 DURATION      : 4 Weeks
 DESCRIPTION   : A text-based personal desktop assistant (Jarvis-style)
                 that responds to typed commands: tells the time/date,
                 opens websites, does quick calculations, tells jokes,
                 takes notes, and more.

                 Voice support (speak replies out loud) is OPTIONAL:
                 if the 'pyttsx3' library is installed, Jarvis will
                 also speak its replies. If not installed, it simply
                 runs in text-only mode - so it works on any machine
                 even without a microphone/speaker, which makes it
                 easy to demo and test.
=====================================================================
"""

import datetime
import webbrowser
import random

# ---------------------------------------------------------------
# Optional voice output - gracefully disabled if pyttsx3 isn't installed
# ---------------------------------------------------------------
try:
    import pyttsx3
    _engine = pyttsx3.init()
    VOICE_AVAILABLE = True
except Exception:
    VOICE_AVAILABLE = False


JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "I told my computer I needed a break, and it said: 'No problem, I'll go to sleep too.'",
    "Why do Python programmers wear glasses? Because they can't C!",
    "There are 10 types of people: those who understand binary, and those who don't.",
]

NOTES_FILE = "jarvis_notes.txt"


def speak(text):
    """Print Jarvis's reply, and also speak it out loud if voice is available."""
    print(f"Jarvis: {text}")
    if VOICE_AVAILABLE:
        _engine.say(text)
        _engine.runAndWait()


def tell_time():
    now = datetime.datetime.now()
    return f"The current time is {now.strftime('%I:%M %p')}."


def tell_date():
    today = datetime.datetime.now()
    return f"Today's date is {today.strftime('%A, %d %B %Y')}."


def open_website(command):
    """Open a known website by keyword, e.g. 'open youtube'."""
    sites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://www.github.com",
        "wikipedia": "https://www.wikipedia.org",
    }
    for keyword, url in sites.items():
        if keyword in command:
            webbrowser.open(url)
            return f"Opening {keyword.capitalize()} for you."
    return "I don't recognise that website. Try: google, youtube, github, wikipedia."


def do_math(command):
    """Very small calculator: 'calculate 12 + 8 * 2'."""
    expression = command.replace("calculate", "").strip()
    try:
        # Only allow safe characters to avoid executing arbitrary code
        allowed_chars = set("0123456789+-*/(). ")
        if not all(ch in allowed_chars for ch in expression):
            return "I can only calculate using numbers and + - * / ( )."
        result = eval(expression, {"__builtins__": {}})
        return f"The answer is {result}."
    except Exception:
        return "Sorry, I couldn't calculate that. Try something like 'calculate 5 + 3'."


def save_note(command):
    note_text = command.replace("note", "", 1).strip()
    if not note_text:
        return "What would you like me to note down?"
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"- {note_text} ({datetime.datetime.now():%Y-%m-%d %H:%M})\n")
    return "Got it, I've saved that note."


def show_notes():
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
        return content if content else "You don't have any saved notes yet."
    except FileNotFoundError:
        return "You don't have any saved notes yet."


def process_command(command):
    """Decide which function to run based on keywords in the command."""
    command = command.lower().strip()

    if "time" in command:
        return tell_time()
    elif "date" in command or "day" in command:
        return tell_date()
    elif command.startswith("open"):
        return open_website(command)
    elif command.startswith("calculate"):
        return do_math(command)
    elif command.startswith("note"):
        return save_note(command)
    elif "show notes" in command or "my notes" in command:
        return show_notes()
    elif "joke" in command:
        return random.choice(JOKES)
    elif "your name" in command or "who are you" in command:
        return "I'm Jarvis, your personal desktop assistant, built in Python."
    elif "hello" in command or "hi" in command:
        return "Hello! How can I help you today?"
    elif command in ("exit", "quit", "bye", "stop"):
        return "__EXIT__"
    else:
        return "I'm not sure how to help with that yet. Try 'help' to see what I can do."


def show_help():
    return (
        "Here's what I can do:\n"
        "  - 'what's the time'        -> tells current time\n"
        "  - 'what's the date'        -> tells today's date\n"
        "  - 'open youtube/google/...'-> opens a website\n"
        "  - 'calculate 5 + 3'        -> does simple math\n"
        "  - 'note buy milk'          -> saves a quick note\n"
        "  - 'show notes'             -> shows all saved notes\n"
        "  - 'tell me a joke'         -> tells a joke\n"
        "  - 'exit' / 'quit'          -> closes Jarvis"
    )


def main():
    print("=" * 60)
    print(" JARVIS - Your Personal Desktop Assistant (text mode)")
    print(" Voice output:", "ENABLED" if VOICE_AVAILABLE else "disabled (pyttsx3 not installed)")
    print(" Type 'help' to see available commands. Type 'exit' to quit.")
    print("=" * 60)

    speak("Hello, I am Jarvis. How can I help you today?")

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nJarvis: Goodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() == "help":
            print(show_help())
            continue

        reply = process_command(user_input)
        if reply == "__EXIT__":
            speak("Goodbye! Have a great day.")
            break

        speak(reply)


if __name__ == "__main__":
    main()
