import pandas as pd

from ai_engine.ml_model import model, difficulty_levels


# 1. Calculate student accuracy
def calculate_accuracy(correct_answers, total_attempts):

    if total_attempts == 0:
        return 0

    accuracy = (correct_answers / total_attempts) * 100

    return accuracy


# 2. Adjust difficulty using rule-based logic
def adjust_difficulty(accuracy, current_difficulty):

    if accuracy >= 80:

        if current_difficulty == "easy":
            return "medium"

        elif current_difficulty == "medium":
            return "hard"

        else:
            return "hard"

    elif accuracy < 40:

        if current_difficulty == "hard":
            return "medium"

        elif current_difficulty == "medium":
            return "easy"

        else:
            return "easy"

    return current_difficulty


# 3. Existing adaptive learning function
def adaptive_learning(
    correct_answers,
    total_attempts,
    current_difficulty
):

    accuracy = calculate_accuracy(
        correct_answers,
        total_attempts
    )

    next_difficulty = adjust_difficulty(
        accuracy,
        current_difficulty
    )

    return {
        "accuracy": round(accuracy, 2),
        "current_difficulty": current_difficulty,
        "recommended_difficulty": next_difficulty
    }


# 4. ML-based adaptive learning function
def ml_adaptive_learning(
    correct_answers,
    total_attempts,
    current_difficulty,
    completion_rate
):

    # Calculate accuracy
    accuracy = calculate_accuracy(
        correct_answers,
        total_attempts
    )

    # Convert difficulty into numeric values
    difficulty_map = {
        "easy": 0,
        "medium": 1,
        "hard": 2
    }

    current_level = difficulty_map[
        current_difficulty.lower()
    ]

    # Prepare student data
    student_data = pd.DataFrame(
        [[accuracy, completion_rate, current_level]],
        columns=[
            "accuracy",
            "completion_rate",
            "current_difficulty"
        ]
    )

    # Predict recommended difficulty
    prediction = model.predict(student_data)[0]

    recommended_difficulty = difficulty_levels[
        prediction
    ]

    # Return student learning results
    return {
        "accuracy": round(accuracy, 2),
        "completion_rate": completion_rate,
        "current_difficulty": current_difficulty,
        "recommended_difficulty": recommended_difficulty
    }


# 5. Test the ML adaptive learning function
if __name__ == "__main__":

    result = ml_adaptive_learning(
        correct_answers=8,
        total_attempts=10,
        current_difficulty="easy",
        completion_rate=90
    )

    print("\nADAPTIVE LEARNING ML TEST")
    print("-----------------------------")

    for key, value in result.items():
        print(key, ":", value)