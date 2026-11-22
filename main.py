from ai_engine.learning_needs_screening import assess_learning_needs
from ai_engine.recommendation import recommend_activities
from ai_engine.adaptive_learning import ml_adaptive_learning
from ai_engine.model_evaluation import evaluate_model
from ai_engine.speech_to_text import convert_speech_to_text
from ai_engine.text_to_speech import speak_text
from ai_engine.simple_language import simplify_instruction
from ai_engine.multilingual_support import translate_instruction
from ai_engine.picture_to_phrase import generate_phrase
from ai_engine.picture_to_phrase import get_available_pictures
from ai_engine.real_life_skills import assess_real_life_skills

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

    phrases = []

    for picture in selected_pictures:

        if picture in PICTURE_PHRASES:
            phrases.append(PICTURE_PHRASES[picture])

    if not phrases:
        return "Please select a picture."

    return " ".join(phrases)


def get_available_pictures():

    return list(PICTURE_PHRASES.keys())


def run_learning_needs_screening():
    print("\nLEARNING NEEDS SCREENING")
    print("------------------------")

    performance = {}

    areas = [
        "Reading",
        "Mathematics",
        "Memory",
        "Attention",
        "Communication"
    ]

    for area in areas:
        while True:
            try:
                score = float(input(f"Enter {area} score (0-100): "))

                if not 0 <= score <= 100:
                    print("Please enter a score between 0 and 100.")
                    continue

                performance[area] = score
                break

            except ValueError:
                print("Please enter a valid number.")

    results = assess_learning_needs(performance)

    print("\nSCREENING RESULTS")
    print("-----------------")

    for area, details in results.items():
        print(f"\nLearning Area: {area}")
        print(f"Score: {details['score']}%")
        print(f"Observation: {details['support']}")
        print(f"Suggestion: {details['recommendation']}")

    print("\nScreening completed!")
    print("These results are educational guidance, not a diagnosis.")


def run_adaptive_learning():
    print("\nADAPTIVE LEARNING")
    print("-----------------")

    try:
        correct_answers = int(input("Enter correct answers: "))
        total_attempts = int(input("Enter total attempts: "))
        completion_rate = float(input("Enter completion rate (0-100): "))

        current_difficulty = input(
            "Enter current difficulty (easy/medium/hard): "
        ).strip().lower()

        if total_attempts <= 0:
            print("Total attempts must be greater than zero.")
            return

        if not 0 <= correct_answers <= total_attempts:
            print("Correct answers must be between 0 and total attempts.")
            return

        if not 0 <= completion_rate <= 100:
            print("Completion rate must be between 0 and 100.")
            return

        if current_difficulty not in ["easy", "medium", "hard"]:
            print("Please enter easy, medium, or hard.")
            return

        result = ml_adaptive_learning(
            correct_answers,
            total_attempts,
            current_difficulty,
            completion_rate
        )

        print("\nADAPTIVE LEARNING RESULTS")
        print("-------------------------")

        for key, value in result.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

    except ValueError:
        print("Please enter valid numbers.")


def run_activity_recommendation():
    print("\nACTIVITY RECOMMENDATION")
    print("-----------------------")

    performance = {}

    skills = ["Reading", "Mathematics", "Memory"]

    for skill in skills:
        while True:
            try:
                score = float(input(f"Enter {skill} accuracy (0-100): "))

                if not 0 <= score <= 100:
                    print("Enter a score between 0 and 100.")
                    continue

                performance[skill] = score
                break

            except ValueError:
                print("Please enter a valid number.")

    recommendations = recommend_activities(performance)

    print("\nRECOMMENDED ACTIVITIES")
    print("----------------------")

    for item in recommendations:
        print(f"\nSkill: {item['skill']}")
        print(f"Activity: {item['activity']}")
        print(f"Level: {item['level']}")
        print(f"Reason: {item['reason']}")

def run_learning_analytics():
    print("\nLEARNING ANALYTICS")
    print("------------------")

    try:
        evaluate_model()

    except FileNotFoundError as error:
        print("Error:", error)

    except Exception as error:
        print("Analytics error:", error)

def run_speech_to_text():
    print("\nSPEECH-TO-TEXT")
    print("----------------")

    audio_path = input("Enter audio file path: ").strip().strip('"')

    try:
        recognized_text = convert_speech_to_text(audio_path)

        print("\nRECOGNIZED TEXT")
        print("----------------")
        print(recognized_text)

    except FileNotFoundError:
        print("Audio file not found. Please check the file path.")

    except Exception as error:
        print("Speech recognition error:", error)

def run_text_to_speech():
    print("\nTEXT-TO-SPEECH")
    print("----------------")

    text = input("Enter text to speak: ")

    try:
        speak_text(text)

    except Exception as error:
        print("Text-to-Speech error:", error)

def run_simple_language():
    print("\nSIMPLE LANGUAGE")
    print("----------------")

    instruction = input("Enter an instruction: ")

    simple_text = simplify_instruction(instruction)

    print("\nSimplified Instruction:")
    print(simple_text)

def run_multilingual_support():
    print("\nMULTILINGUAL SUPPORT")
    print("--------------------")

    instruction = input("Enter an instruction: ")

    language = input(
        "Enter language (English/Kannada): "
    ).strip().title()

    translated_text = translate_instruction(
        instruction,
        language
    )

    print("\nTRANSLATED INSTRUCTION:")
    print(translated_text)

def run_picture_to_phrase():
    print("\nPICTURE-TO-PHRASE COMMUNICATION")
    print("--------------------------------")

    pictures = get_available_pictures()

    print("\nAvailable pictures:")
    for picture in pictures:
        print("-", picture)

    selected = input(
        "\nEnter selected picture names separated by commas: "
    ).strip().lower()

    selected_pictures = [
        picture.strip() for picture in selected.split(",")
    ]

    phrase = generate_phrase(selected_pictures)

    print("\nGENERATED PHRASE:")
    print(phrase)

# Real-Life Skills Assessment Module

def assess_real_life_skills(student_answers):

    questions = {
        "Money Management": {
            "question": "Which note has a value of 100 rupees?",
            "answer": "100",
            "suggestion": "Practice identifying currency and simple money calculations."
        },

        "Time Recognition": {
            "question": "How many hours are there in one day?",
            "answer": "24",
            "suggestion": "Practice reading clocks and understanding daily routines."
        },

        "Shopping Skills": {
            "question": "A pencil costs 5 rupees. What is the cost of 2 pencils?",
            "answer": "10",
            "suggestion": "Practice identifying prices and adding shopping costs."
        },

        "Everyday Decision-Making": {
            "question": "What should you do before crossing a road?",
            "answer": "look both ways",
            "suggestion": "Practice making safe everyday decisions."
        }
    }

    results = {}

    for skill, details in questions.items():

        user_answer = str(
            student_answers.get(skill, "")
        ).strip().lower()

        correct_answer = details["answer"].lower()

        is_correct = user_answer == correct_answer

        results[skill] = {
            "question": details["question"],
            "your_answer": user_answer,
            "correct_answer": correct_answer,
            "result": "Correct" if is_correct else "Needs practice",
            "suggestion": (
                "Great work! Continue practising."
                if is_correct
                else details["suggestion"]
            )
        }

    total = len(questions)

    correct = sum(
        1 for result in results.values()
        if result["result"] == "Correct"
    )

    return {
        "total_questions": total,
        "correct_answers": correct,
        "incorrect_answers": total - correct,
        "score": round((correct / total) * 100, 2),
        "results": results
    }
def run_real_life_skills():
    print("\nREAL-LIFE SKILLS ASSESSMENT")
    print("---------------------------")

    questions = {
        "Money Management": "Which note has a value of 100 rupees?",
        "Time Recognition": "How many hours are there in one day?",
        "Shopping Skills": "A pencil costs 5 rupees. What is the cost of 2 pencils?",
        "Everyday Decision-Making": "What should you do before crossing a road?"
    }

    student_answers = {}

    for skill, question in questions.items():
        print(f"\n{skill}")
        print(question)
        student_answers[skill] = input("Your answer: ")

    result = assess_real_life_skills(student_answers)

    print("\nASSESSMENT RESULTS")
    print("------------------")

    print("Total Questions:", result["total_questions"])
    print("Correct Answers:", result["correct_answers"])
    print("Incorrect Answers:", result["incorrect_answers"])
    print("Score:", result["score"], "%")

    for skill, details in result["results"].items():
        print(f"\nSkill: {skill}")
        print("Result:", details["result"])
        print("Suggestion:", details["suggestion"])

def main():
    while True:
        print("\n===================================")
        print("       AI LEARNING APPLICATION")
        print("===================================")

        print("1. Learning Needs Screening")
        print("2. Adaptive Learning")
        print("3. Learning Analytics")
        print("4. Activity Recommendation")
        print("5. Speech-to-Text")
        print("6. Text-to-Speech")
        print("7. Simple Language")
        print("8. Multilingual Support")
        print("9. Picture to Phrase")
        print("10. Real-Life Skills")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            run_learning_needs_screening()

        elif choice == "2":
            run_adaptive_learning()

        elif choice == "3":
            run_learning_analytics()

        elif choice == "4":
            run_activity_recommendation()

        elif choice =="5":
            run_speech_to_text()

        elif choice == "0":
            print("\nThank you for using the AI Learning Application!")

        elif choice =="6":
            run_text_to_speech()
        elif choice =="7":
            run_simple_language()

        elif choice =="8":
            run_multilingual_support()

        elif choice =="9":
            run_picture_to_phrase()

        elif choice =="10":
            run_real_life_skills()
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()