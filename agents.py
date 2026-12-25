def evaluate_stakeholders(question):

    question = question.lower()

    if "business" in question or "shop" in question or "company" in question:

        agents = {
            "Owner Agent": "Considers business expenses, income and growth.",
            "Customer Agent": "Considers product quality, prices and satisfaction.",
            "Employee Agent": "Considers workload and working conditions."
        }

    elif "university" in question or "student" in question or "exam" in question:

        agents = {
            "Student Agent": "Considers learning, workload and study time.",
            "Teacher Agent": "Considers education quality and performance.",
            "Administration Agent": "Considers university resources and policies."
        }

    else:

        agents = {
            "Decision Maker Agent": "Considers the main goal and choices.",
            "People Agent": "Considers effects on other people.",
            "Resource Agent": "Considers time, money and resources."
        }

    return agents


def evaluate_outcomes(question):

    question = question.lower()

    if "business" in question or "shop" in question:

        benefits = [
            "New business opportunities",
            "Chance to earn money",
            "Business experience"
        ]

        risks = [
            "Financial challenges",
            "Low customer demand",
            "Time management problems"
        ]

    elif "university" in question or "exam" in question:

        benefits = [
            "Better learning",
            "Improved academic skills",
            "Practical experience"
        ]

        risks = [
            "Academic pressure",
            "Time management problems",
            "Extra workload"
        ]

    else:

        benefits = [
            "New opportunities",
            "Better experience",
            "Personal development"
        ]

        risks = [
            "Unexpected problems",
            "Limited resources",
            "Possible challenges"
        ]

    return benefits, risks