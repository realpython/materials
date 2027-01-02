import platform
import subprocess


class TextToSpeechAPIClient:
    def __init__(self, command=None):
        self.command = command or get_default_command()

    def say(self, text):
        subprocess.call(self.command(text))


def get_default_command():
    match platform.system():
        case "Darwin":
            return lambda text: ["say", text]
        case "Linux":
            return lambda text: ["spd-say", text]
        case "Windows":
            return (
                lambda text: 'PowerShell -Command "Add-Type –AssemblyName System.Speech; '
                "(New-Object System.Speech.Synthesis.SpeechSynthesizer)."
                f"Speak('{text}');\""
            )
