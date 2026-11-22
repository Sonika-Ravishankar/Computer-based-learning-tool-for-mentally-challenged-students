def calculate_learning_progress(activity_attempts):

    total_activities = len(activity_attempts)

    if total_activities == 0:
        return {
            "total_activities": 0,
            "correct_answers": 0,
            "incorrect_answers": 0,
            "accuracy": 0,
            "skill_performance": {},
            "areas_to_practice": [],
            "strong_areas": []
        }

    correct_answers = sum(
        1 for attempt in activity_attempts
        if attempt["correct"]
    )

    incorrect_answers = total_activities - correct_answers

    accuracy = (correct_answers / total_activities) * 100

    skill_performance = {}

    for attempt in activity_attempts:

        skill = attempt["skill"]

        if skill not in skill_performance:
            skill_performance[skill] = {
                "correct": 0,
                "total": 0
            }

        skill_performance[skill]["total"] += 1

        if attempt["correct"]:
            skill_performance[skill]["correct"] += 1

    areas_to_practice = []
    strong_areas = []

    for skill, data in skill_performance.items():

        skill_accuracy = (
            data["correct"] / data["total"]
        ) * 100

        data["accuracy"] = round(skill_accuracy, 2)

        if skill_accuracy < 60:
            areas_to_practice.append(skill)

        elif skill_accuracy >= 80:
            strong_areas.append(skill)

    return {
        "total_activities": total_activities,
        "correct_answers": correct_answers,
        "incorrect_answers": incorrect_answers,
        "accuracy": round(accuracy, 2),
        "skill_performance": skill_performance,
        "areas_to_practice": areas_to_practice,
        "strong_areas": strong_areas
    }