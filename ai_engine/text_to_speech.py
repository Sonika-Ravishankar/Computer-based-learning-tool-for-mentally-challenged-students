import pyttsx3


def speak_text(text):

    if not text or not text.strip():
        print("No text available to speak.")
        return

    engine = pyttsx3.init()

    # Set speaking speed
    engine.setProperty("rate", 150)

    # Set volume
    engine.setProperty("volume", 1.0)

    # Convert text into speech
    engine.say(text)
    engine.runAndWait()

    print("Speech completed successfully!")