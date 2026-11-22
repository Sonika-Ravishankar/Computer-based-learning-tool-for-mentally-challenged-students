from ai_engine.ml_model import model, difficulty_levels
import pandas as pd

student = pd.DataFrame(
    [[40, 45, 0]],
    columns=[
        "accuracy",
        "completion_rate",
        "current_difficulty"
    ]
)

result = model.predict(student)[0]

print("STUDENT ML TEST")
print("---------------------------")
print("Predicted Difficulty:", difficulty_levels[result])