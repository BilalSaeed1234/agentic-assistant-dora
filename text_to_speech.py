import os
import platform
import subprocess
from gtts import gTTS

def text_to_speech_with_gtts(input_text, output_filepath="output_audio.mp3"):
    """
    Convert text to speech using gTTS and play it using built-in tools.
    """
    language = "en"

    # Generate speech
    tts = gTTS(text=input_text, lang=language, slow=False)
    tts.save(output_filepath)

    # Detect OS and play
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            import winsound
            winsound.PlaySound(output_filepath, winsound.SND_FILENAME)
        elif os_name == "Linux":  # Linux
            subprocess.run(['mpg123', output_filepath])  # better mp3 player
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


# Example usage
if __name__ == "__main__":
    text = "Hi, I am Dora! I am speaking with gTTS, which is free to use."
    text_to_speech_with_gtts(text, "test_gtts.mp3")
