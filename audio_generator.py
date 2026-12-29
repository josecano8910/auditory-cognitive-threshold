
import pyttsx3
from pathlib import Path

# Initialize speech engine
engine = pyttsx3.init()

# Configure speech
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

# Audio output directory
AUDIO_DIR = Path("stimuli")
AUDIO_DIR.mkdir(exist_ok=True)

def generate_audio(number):
    """
    Generate a spoken-number audio file.
    """

    filename = AUDIO_DIR / f"number_{number}.wav"

    engine.save_to_file(
        str(number),
        str(filename)
    )

    engine.runAndWait()

    print(f"Generated: {filename}")


if __name__ == "__main__":

    for number in range(1, 10):
        generate_audio(number)

    print("\nAudio generation complete.")
