# Simple Language Instructions Module

def simplify_instruction(instruction):

    simple_instructions = {
        "Please select the correct answer from the available options.":
            "Choose the right answer.",

        "Please identify the objects shown in the picture.":
            "Look at the picture and name the objects.",

        "Calculate the sum of the given numbers.":
            "Add the numbers.",

        "Read the following sentence carefully.":
            "Read this sentence.",

        "Please arrange the numbers in ascending order.":
            "Arrange the numbers from smallest to biggest.",

        "Please listen carefully and repeat the words.":
            "Listen and say the words."
    }

    return simple_instructions.get(
        instruction,
        "Let's try this activity one step at a time."
    )