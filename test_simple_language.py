from ai_engine.simple_language import simplify_instruction

instructions = [
    "Please select the correct answer from the available options.",
    "Calculate the sum of the given numbers.",
    "Please listen carefully and repeat the words."
]

print("\nSIMPLE LANGUAGE INSTRUCTIONS")
print("----------------------------")

for instruction in instructions:
    simple = simplify_instruction(instruction)

    print("\nOriginal:", instruction)
    print("Simplified:", simple)

print("\nTesting completed!")