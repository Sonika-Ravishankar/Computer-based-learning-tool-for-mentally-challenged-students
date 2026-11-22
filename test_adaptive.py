from ai_engine.adaptive_learning import ml_adaptive_learning

result = ml_adaptive_learning(
    correct_answers=8,
    total_attempts=10,
    current_difficulty="easy",
    completion_rate=90
)

print("ADAPTIVE LEARNING ML TEST")
print("-----------------------------")

for key, value in result.items():
    print(key, ":", value)