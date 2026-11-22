# Real-Life Skills Assessment Module

def assess_real_life_skills(student_answers):

    questions = {
        "Money Management": {
            "question": "Which note has a value of 100 rupees?",
            "answer": "100",
            "accepted": ["100", "100 rupees", "rs 100"],
            "suggestion": "Practice identifying currency and simple money calculations."
        },

        "Time Recognition": {
            "question": "How many hours are there in one day?",
            "answer": "24",
            "accepted": ["24", "24 hours"],
            "suggestion": "Practice reading clocks and understanding daily routines."
        },

        "Shopping Skills": {
            "question": "A pencil costs 5 rupees. What is the cost of 2 pencils?",
            "answer": "10",
            "accepted": ["10", "10 rupees", "rs 10"],
            "suggestion": "Practice identifying prices and adding shopping costs."
        },

        "Everyday Decision-Making": {
            "question": "What should you do before crossing a road?",
            "answer": "Look both ways",
            "accepted": [
                "look both ways",
                "look both ways and cross when safe",
                "look left and right",
                "check both sides"
            ],
            "suggestion": "Practice making safe everyday decisions."
        }
    }

    results = {}

    for skill, details in questions.items():

        user_answer = str(
            student_answers.get(skill, "")
        ).strip().lower()

        accepted_answers = [
            answer.lower().strip()
            for answer in details["accepted"]
        ]

        # Check whether the answer is acceptable
        is_correct = user_answer in accepted_answers

        results[skill] = {
            "question": details["question"],
            "your_answer": user_answer,
            "correct_answer": details["answer"],
            "result": "Correct" if is_correct else "Needs practice",
            "suggestion": (
                "Great work! Continue practising."
                if is_correct
                else details["suggestion"]
            )
        }

    total = len(questions)

    correct = sum(
        1 for result in results.values()
        if result["result"] == "Correct"
    )

    return {
        "total_questions": total,
        "correct_answers": correct,
        "incorrect_answers": total - correct,
        "score": round((correct / total) * 100, 2),
        "results": results
    }