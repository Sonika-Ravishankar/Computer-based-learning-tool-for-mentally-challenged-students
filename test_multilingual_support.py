from ai_engine.multilingual_support import translate_instruction

instructions = [
    "Choose the right answer.",
    "Add the numbers.",
    "Listen and say the words.",
    "Read this sentence."
]

print("\nMULTILINGUAL SUPPORT TEST")
print("-------------------------")

for instruction in instructions:

    english = translate_instruction(instruction, "English")
    kannada = translate_instruction(instruction, "Kannada")

    print("\nEnglish:", english)
    print("Kannada:", kannada)

print("\nTesting completed!")