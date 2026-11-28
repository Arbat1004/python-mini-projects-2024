# Voice Message Typer

A voice-controlled text typing program that listens through a microphone and types recognized speech into the currently active application.

## Requirements

- Python 3.9 or newer
- A working microphone
- Internet access for Google Speech Recognition
- Desktop permissions for automated typing and key presses

Install dependencies:

```bash
pip install -r requirements.txt
```

On Linux, PyAutoGUI may require additional system packages such as `python3-tk` and `scrot`.

## Run

```bash
cd Voice-Message-Typer
python voice_message_typer.py
```

Press Enter, wait for the countdown, and speak. Focus the text field or application where text should be typed before starting.

## Voice commands

- Other recognized phrases: type the phrase
- `send`: press Enter
- `next line`: press Shift+Enter
- `space`: press the Space key
- `clear`: select all and erase the text
- `close`: stop the program

## Note

`"bhej"` is also accepted as a send command. Recognition is provided by Google's speech recognition service and is not available offline.
