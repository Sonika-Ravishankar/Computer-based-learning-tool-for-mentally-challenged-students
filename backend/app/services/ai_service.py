import sys
from pathlib import Path

# Locate the outer project folder
PROJECT_ROOT = Path(__file__).resolve().parents[4]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Import the AI function
from ai_engine.adaptive_learning import ml_adaptive_learning


def get_adaptive_learning_recommendation(
    correct_answers,
    total_attempts,
    current_difficulty,
    completion_rate
):
    if total_attempts <= 0:
        raise ValueError("Total attempts must be greater than zero.")

    if correct_answers < 0 or correct_answers > total_attempts:
        raise ValueError("Invalid number of correct answers.")

    if current_difficulty.lower() not in ["easy", "medium", "hard"]:
        raise ValueError("Invalid difficulty level.")

    if not 0 <= completion_rate <= 100:
        raise ValueError("Completion rate must be between 0 and 100.")

    return ml_adaptive_learning(
        correct_answers=correct_answers,
        total_attempts=total_attempts,
        current_difficulty=current_difficulty,
        completion_rate=completion_rate
    )