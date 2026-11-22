import pandas as pd
import joblib

from pathlib import Path

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


# File locations
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "student_difficulty_model.pkl"
DATA_PATH = BASE_DIR / "student_learning_data.csv"


# Difficulty levels
difficulty_levels = {
    0: "Easy",
    1: "Medium",
    2: "Hard"
}


# Global model
model = None


# 1. Train the ML model
def train_model():

    # Check dataset
    if not DATA_PATH.exists():
        raise FileNotFoundError("Student dataset not found.")

    # Load dataset from CSV
    df = pd.read_csv(DATA_PATH)

    required_columns = [
        "accuracy",
        "completion_rate",
        "current_difficulty",
        "recommended_difficulty"
    ]

    if not all(column in df.columns for column in required_columns):
        raise ValueError("Dataset is missing required columns.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    # Separate input and output
    X = df[
        [
            "accuracy",
            "completion_rate",
            "current_difficulty"
        ]
    ]

    y = df["recommended_difficulty"]

    # Split training and testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Create model
    trained_model = DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    )

    # Train model
    trained_model.fit(X_train, y_train)

    # Test model
    predictions = trained_model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nMACHINE LEARNING MODEL RESULTS")
    print("--------------------------------")

    print("Dataset records:", len(df))
    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))

    print("Model Accuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")

    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1, 2],
        target_names=["Easy", "Medium", "Hard"],
        zero_division=0
    ))

    # Save trained model
    joblib.dump(trained_model, MODEL_PATH)

    print("Model saved successfully!")

    return trained_model


# 2. Predict a new student
def predict_student(student_data):

    if model is None:
        raise RuntimeError("ML model is not loaded.")

    prediction = model.predict(student_data)[0]

    return difficulty_levels[prediction]


# 3. Run training
if __name__ == "__main__":

    model = train_model()

    new_student = pd.DataFrame(
        [[85, 90, 1]],
        columns=[
            "accuracy",
            "completion_rate",
            "current_difficulty"
        ]
    )

    result = predict_student(new_student)

    print("\nNEW STUDENT PREDICTION")
    print("--------------------------------")

    print("Accuracy: 85%")
    print("Completion Rate: 90%")
    print("Current Difficulty: Medium")
    print("Recommended Difficulty:", result)


else:

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. "
            "Run python ai_engine/ml_model.py first."
        )

    model = joblib.load(MODEL_PATH)

    print("Existing ML model loaded successfully!")