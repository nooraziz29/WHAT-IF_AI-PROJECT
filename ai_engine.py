def generate_analysis(question):

    question = question.lower().strip()

    if len(question) < 5:
        return None, "Please enter a longer question."

    topic = question.replace("?", "").capitalize()

    if any(word in question for word in ["business", "shop", "restaurant", "company"]):

        branches = [
            {
                "name": "Business Growth",
                "steps": [
                    "Find interested customers",
                    "Increase product sales",
                    "Build customer trust",
                    "Expand the business"
                ]
            },
            {
                "name": "Business Challenges",
                "steps": [
                    "Face market competition",
                    "Experience low sales",
                    "Review business expenses",
                    "Improve business strategy"
                ]
            },
            {
                "name": "Business Development",
                "steps": [
                    "Research customer needs",
                    "Improve products",
                    "Promote the business",
                    "Reach new customers"
                ]
            }
        ]

        benefits = [
            "Opportunity to earn income",
            "Development of business skills",
            "Possibility of business growth"
        ]

        risks = [
            "Financial losses",
            "Strong market competition",
            "Unexpected business expenses"
        ]

    elif any(word in question for word in ["study", "university", "exam", "education"]):

        branches = [
            {
                "name": "Academic Improvement",
                "steps": [
                    "Create a study plan",
                    "Practice regularly",
                    "Improve understanding",
                    "Achieve learning goals"
                ]
            },
            {
                "name": "Study Challenges",
                "steps": [
                    "Face difficult topics",
                    "Experience study pressure",
                    "Seek guidance",
                    "Improve preparation"
                ]
            },
            {
                "name": "Practical Learning",
                "steps": [
                    "Join practical activities",
                    "Work on projects",
                    "Develop new skills",
                    "Gain experience"
                ]
            }
        ]

        benefits = [
            "Better knowledge",
            "Improved academic skills",
            "More learning opportunities"
        ]

        risks = [
            "Study pressure",
            "Time management challenges",
            "Difficult subjects"
        ]

    else:

        branches = [
            {
                "name": "Positive Possibility",
                "steps": [
                    "Explore the new opportunity",
                    "Gain useful experience",
                    "Develop new skills",
                    "Achieve a possible positive result"
                ]
            },
            {
                "name": "Possible Challenges",
                "steps": [
                    "Face an unexpected problem",
                    "Understand the situation",
                    "Explore possible solutions",
                    "Learn from the experience"
                ]
            },
            {
                "name": "Alternative Outcome",
                "steps": [
                    "Consider another option",
                    "Compare available choices",
                    "Make necessary changes",
                    "Reach a different result"
                ]
            }
        ]

        benefits = [
            "New learning opportunities",
            "Personal experience",
            "Chance to explore different choices"
        ]

        risks = [
            "Unexpected challenges",
            "Limited resources",
            "Uncertain results"
        ]

    result = {
        "answer": "This question may lead to different outcomes depending on the situation.",
        "branches": branches,
        "benefits": benefits,
        "risks": risks
    }

    return result, None