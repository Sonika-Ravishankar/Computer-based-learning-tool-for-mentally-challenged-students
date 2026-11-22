from ai_engine.real_life_skills import assess_real_life_skills

student_answers = {
    "Money Management": "100",
    "Time Recognition": "24",
    "Shopping Skills": "10",
    "Everyday Decision-Making": "look both ways"
}

results = assess_real_life_skills(student_answers)

print("\nREAL-LIFE SKILLS ASSESSMENT")
print("----------------------------")

for skill, details in results["results"].items():

    print("\nSkill:", skill)
    print("Question:", details["question"])
    print("Your Answer:", details["your_answer"])
    print("Result:", details["result"])
    print("Suggestion:", details["suggestion"])

print("\nTotal Questions:", results["total_questions"])
print("Correct Answers:", results["correct_answers"])
print("Incorrect Answers:", results["incorrect_answers"])
print("Overall Score:", results["score"], "%")

print("\nAssessment Completed!")