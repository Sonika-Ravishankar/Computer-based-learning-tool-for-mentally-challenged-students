# Picture-to-Phrase Communication Assistance

PICTURE_PHRASES = {
    "water": "I want water.",
    "food": "I want food.",
    "help": "Please help me.",
    "happy": "I feel happy.",
    "sad": "I feel sad.",
    "break": "I need a break.",
    "play": "I want to play.",
    "home": "I want to go home.",
    "toilet": "I need to use the toilet.",
    "teacher": "I want to talk to my teacher."
}


def generate_phrase(selected_pictures):

    if not selected_pictures:
        return "Please select a picture."

    phrases = []

    for picture in selected_pictures:

        picture = str(picture).lower().strip()

        phrase = PICTURE_PHRASES.get(
            picture,
            "I want " + picture + "."
        )

        phrases.append(phrase)

    return " ".join(phrases)
def get_available_pictures():
    import os

    picture_folder = os.path.join(
        os.path.dirname(__file__),
        "pictures"
    )

    if not os.path.exists(picture_folder):
        return []

    return [
        file for file in os.listdir(picture_folder)
        if file.lower().endswith((".png", ".jpg", ".jpeg"))
    ]