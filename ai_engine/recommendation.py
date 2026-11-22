def recommend_activities(student_performance):

    recommendations = []

    for skill, accuracy in student_performance.items():

        if accuracy < 60:
            recommendations.append({
                "skill": skill,
                "activity": f"Basic {skill} practice",
                "level": "Easy",
                "reason": "More practice may help strengthen this skill."
            })

        elif accuracy < 80:
            recommendations.append({
                "skill": skill,
                "activity": f"Interactive {skill} learning game",
                "level": "Medium",
                "reason": "Continue practising this skill."
            })

        else:
            recommendations.append({
                "skill": skill,
                "activity": f"Advanced {skill} activity",
                "level": "Hard",
                "reason": "Ready to try a more challenging activity."
            })

    return recommendations