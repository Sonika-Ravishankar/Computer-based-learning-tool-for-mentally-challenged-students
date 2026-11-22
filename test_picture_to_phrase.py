from ai_engine.picture_to_phrase import (
    generate_phrase,
    get_available_pictures
)

print("PICTURE-TO-PHRASE COMMUNICATION")
print("--------------------------------")

print("Available pictures:")
print(get_available_pictures())

selected_pictures = ["water"]

result = generate_phrase(selected_pictures)

print("\nSelected picture:", selected_pictures)
print("Generated phrase:", result)

print("\nAnother example:")

selected_pictures = ["help"]

result = generate_phrase(selected_pictures)

print("Generated phrase:", result)