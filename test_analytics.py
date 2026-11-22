from ai_engine.analytics import calculate_learning_progress

student_attempts = [
    {"skill": "alphabets", "correct": True},
    {"skill": "alphabets", "correct": False},
    {"skill": "numbers", "correct": True},
    {"skill": "numbers", "correct": True},
    {"skill": "colours", "correct": True},
    {"skill": "colours", "correct": True},
    {"skill": "colours", "correct": False},
]

report = calculate_learning_progress(student_attempts)

print("STUDENT LEARNING PROGRESS REPORT")
print("--------------------------------")

print("Total Activities:", report["total_activities"])
print("Correct Answers:", report["correct_answers"])
print("Incorrect Answers:", report["incorrect_answers"])
print("Overall Accuracy:", report["accuracy"], "%")

print("\nSkill Performance:")

for skill, data in report["skill_performance"].items():
    print(skill, ":", data["accuracy"], "%")

print("\nAreas to Practice:", report["areas_to_practice"])
print("Strong Areas:", report["strong_areas"])