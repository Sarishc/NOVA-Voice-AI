import subprocess

def speak_text_mac(text: str) -> None:
    """
    Use macOS 'say' command to speak the given text.
    """
    if not text:
        return
    subprocess.run(["say", text])
