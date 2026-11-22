from ai_engine.recommendation import recommend_activities

student_performance = {
    "alphabets": 40,
    "numbers": 70,
    "colours": 90
}

results = recommend_activities(student_performance)

print("PERSONALIZED LEARNING RECOMMENDATIONS")
print("-------------------------------------")

for item in results:
    print("\nSkill:", item["skill"])
    print("Activity:", item["activity"])
    print("Level:", item["level"])
    print("Reason:", item["reason"])