from faster_whisper import WhisperModel


# Load a pretrained speech recognition model
model = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8"
)


def convert_speech_to_text(audio_path, language=None):

    segments, info = model.transcribe(
        audio_path,
        language=language
    )

    recognized_text = " ".join(
        segment.text.strip() for segment in segments
    )

    return recognized_text


# Test the module
if __name__ == "__main__":

    audio_file = input("Enter audio file path: ")

    result = convert_speech_to_text(audio_file)

    print("\nRecognized Speech:")
    print(result)