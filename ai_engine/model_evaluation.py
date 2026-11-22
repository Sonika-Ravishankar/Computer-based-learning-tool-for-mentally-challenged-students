import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


def evaluate_model():

    # Load trained model
    model_path = Path(__file__).resolve().parent / "student_difficulty_model.pkl"

    if not model_path.exists():
        raise FileNotFoundError(
            "Trained model not found. "
            "Please run python ai_engine/ml_model.py first."
        )

    model = joblib.load(model_path)

    # Student learning dataset
    data = {
        "accuracy": [
            20, 30, 40, 45, 50,
            55, 60, 65, 70, 75,
            80, 85, 90, 95, 100
        ],

        "completion_rate": [
            30, 40, 45, 50, 55,
            60, 65, 70, 75, 80,
            85, 90, 90, 95, 100
        ],

        "current_difficulty": [
            0, 0, 0, 0, 0,
            1, 1, 1, 1, 1,
            1, 1, 2, 2, 2
        ],

        "recommended_difficulty": [
            0, 0, 0, 0, 0,
            0, 1, 1, 1, 1,
            2, 2, 2, 2, 2
        ]
    }

    df = pd.DataFrame(data)

    X = df[
        ["accuracy", "completion_rate", "current_difficulty"]
    ]

    y = df["recommended_difficulty"]

    # Split testing data
    _, X_test, _, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Predict test results
    predictions = model.predict(X_test)

    # Calculate evaluation metrics
    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions, average="macro", zero_division=0
    )

    recall = recall_score(
        y_test, predictions, average="macro", zero_division=0
    )

    f1 = f1_score(
        y_test, predictions, average="macro", zero_division=0
    )

    print("\nMODEL EVALUATION RESULTS")
    print("-----------------------------")

    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("Precision:", round(precision * 100, 2), "%")
    print("Recall:", round(recall * 100, 2), "%")
    print("F1-Score:", round(f1 * 100, 2), "%")

    # Classification report
    print("\nCLASSIFICATION REPORT")

    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1, 2],
        target_names=["Easy", "Medium", "Hard"],
        zero_division=0
    ))

    # Confusion matrix
    print("\nCONFUSION MATRIX")

    print(confusion_matrix(
        y_test,
        predictions,
        labels=[0, 1, 2]
    ))

    # Actual vs predicted results
    print("\nPREDICTION PERFORMANCE")

    results = pd.DataFrame({
        "Actual Difficulty": y_test.map({
            0: "Easy", 1: "Medium", 2: "Hard"
        }).values,

        "Predicted Difficulty": pd.Series(predictions).map({
            0: "Easy", 1: "Medium", 2: "Hard"
        }).values
    })

    print(results.to_string(index=False))

    print("\nModel evaluation completed!")


if __name__ == "__main__":
    evaluate_model()