from ai_engine.text_to_speech import speak_text
from ai_engine.picture_to_phrase import generate_phrase

# Generate a phrase from a selected picture
selected_pictures = ["water"]

phrase = generate_phrase(selected_pictures)

print("Generated phrase:", phrase)

# Convert the phrase into speech
speak_text(phrase)