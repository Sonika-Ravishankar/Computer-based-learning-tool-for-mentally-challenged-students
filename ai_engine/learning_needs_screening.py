# Learning Needs Screening Module

def assess_learning_needs(student_performance):

    learning_areas = {
        "Reading": "Practice reading short words and sentences.",
        "Mathematics": "Practice basic addition, subtraction and counting.",
        "Memory": "Practice remembering pictures, numbers and sequences.",
        "Attention": "Try short activities with fewer distractions.",
        "Communication": "Practice expressing answers using words or pictures."
    }

    results = {}

    for area, score in student_performance.items():

        if area not in learning_areas:
            continue

        if not isinstance(score, (int, float)) or not 0 <= score <= 100:
            raise ValueError(
                f"{area} score must be between 0 and 100."
            )

        if score < 60:
            support = "More practice may be helpful"
            recommendation = learning_areas[area]

        elif score < 80:
            support = "Some additional practice may be helpful"
            recommendation = learning_areas[area]

        else:
            support = "Current activities appear manageable"
            recommendation = "Continue practising and explore new activities."

        results[area] = {
            "score": score,
            "support": support,
            "recommendation": recommendation
        }

    return results


if __name__ == "__main__":

    sample_performance = {
        "Reading": 45,
        "Mathematics": 75,
        "Memory": 55,
        "Attention": 85,
        "Communication": 70
    }

    results = assess_learning_needs(sample_performance)

    print("\nLEARNING NEEDS SCREENING RESULTS")
    print("--------------------------------")

    for area, details in results.items():
        print(f"\nLearning Area: {area}")
        print(f"Score: {details['score']}%")
        print(f"Observation: {details['support']}")
        print(f"Suggestion: {details['recommendation']}")

    print("\nScreening completed!")
    print("These results are educational guidance, not a diagnosis.")