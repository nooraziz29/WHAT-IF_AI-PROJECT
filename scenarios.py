import networkx as nx

def build_scenario(question, depth=3):

    question = question.lower()

    graph = nx.DiGraph()

    start = "Your Question"

    graph.add_node(start)

    if "business" in question or "shop" in question:

        branches = [
            ["Start Business", "Get Customers", "Increase Sales", "Business Growth"],
            ["Start Business", "Low Sales", "Review Expenses", "Improve Strategy"],
            ["Delay Business", "Research Market", "Prepare Budget", "Better Planning"]
        ]

    elif "freelancing" in question or "job" in question:

        branches = [
            ["Start Part-time Work", "Gain Experience", "Build Portfolio", "More Opportunities"],
            ["Start Part-time Work", "Busy Schedule", "Less Study Time", "Academic Pressure"],
            ["Wait for Vacation", "Focus on Studies", "Learn New Skills", "Prepared Start"]
        ]

    elif "university" in question or "exam" in question:

        branches = [
            ["Project Based Learning", "Practical Work", "Teamwork", "Better Skills"],
            ["Project Based Learning", "Group Problems", "Unequal Work", "Fairness Issues"],
            ["Traditional Exams", "Written Preparation", "Individual Assessment", "Theory Practice"]
        ]

    else:

        branches = [
            ["Choose Option A", "Possible Benefits", "New Opportunities"],
            ["Choose Option A", "Possible Problems", "Extra Challenges"],
            ["Choose Option B", "Lower Risk", "Gradual Progress"]
        ]

    for branch in branches:

        previous = start

        for step in branch[:depth]:

            graph.add_edge(previous, step)

            previous = step

    return graph, start