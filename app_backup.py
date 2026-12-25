import streamlit as st
import networkx as nx

from whatif.algorithms import bfs, dfs, a_star, minimax, alpha_beta
from whatif.agents import evaluate_stakeholders
from whatif.ai_engine import generate_analysis
from whatif.visuals import show_tree

st.set_page_config(
    page_title="WHAT IF? AI Simulator",
    page_icon="🔮",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080b1b, #17112e, #090d20);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.main-title {
    text-align: center;
    font-size: 58px;
    font-weight: 800;
    color: #c4a5ff;
}
.subtitle {
    text-align: center;
    font-size: 19px;
    color: #b8b5d1;
}
.stButton > button {
    background: linear-gradient(90deg, #7946ff, #b14cff);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}
.stTextArea textarea {
    background-color: #171b35;
    color: white;
    border: 1px solid #8055d8;
    border-radius: 12px;
}
.card {
    background: #191d38;
    border: 1px solid #39305e;
    border-radius: 15px;
    padding: 20px;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🔮 WHAT IF?</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">THE AI CONSEQUENCE SIMULATOR</div>',
    unsafe_allow_html=True
)

st.write("")
st.markdown(
    '<div class="subtitle">Explore possibilities. Understand consequences. Make better decisions.</div>',
    unsafe_allow_html=True
)

st.write("---")

with st.sidebar:
    st.title("⚙️ Settings")
    algorithm = st.selectbox(
        "Select AI Algorithm",
        ["BFS", "DFS", "A*", "Minimax", "Alpha-Beta Pruning"]
    )
    depth = st.slider("Scenario Depth", 1, 4, 3)
    st.write("---")
    st.caption("WHAT IF? | AI Decision Support System")

st.markdown("### 💭 Ask Your What If Question")

question = st.text_area(
    "Enter your question",
    placeholder="What if I start dancing instead of studying?",
    height=120
)

if st.button("✨ RUN SIMULATION"):

    if len(question.strip()) < 5:
        st.warning("Please enter a longer question.")

    else:
        analysis, error = generate_analysis(question)

        if error:
            st.error(error)

        else:
            graph = nx.DiGraph()
            start = "Your Question"
            graph.add_node(start)

            for branch in analysis["branches"]:
                previous = start
                steps = [branch["name"]] + branch["steps"]

                for step in steps[:depth + 1]:
                    graph.add_edge(previous, step)
                    previous = step

            agents = evaluate_stakeholders(question)

            st.success("Simulation Completed!")

            st.markdown("### 📌 Your Question")
            st.markdown(
                f'<div class="card">{question}</div>',
                unsafe_allow_html=True
            )

            st.markdown("### 🧠 AI Analysis")
            st.write(analysis["answer"])

            st.markdown("### 👥 Stakeholder Perspectives")

            cols = st.columns(len(agents))

            for i, (name, detail) in enumerate(agents.items()):
                with cols[i]:
                    st.markdown(
                        f'<div class="card"><h4>{name}</h4><p>{detail}</p></div>',
                        unsafe_allow_html=True
                    )

            st.markdown("### 🔍 Algorithm Results")

            if algorithm == "BFS":
                result = bfs(graph, start, depth)
                for path in result:
                    st.write(" → ".join(path))

            elif algorithm == "DFS":
                result = dfs(graph, start, depth)
                for path in result:
                    st.write(" → ".join(path))

            elif algorithm == "A*":
                leaves = [
                    node for node in graph.nodes
                    if graph.out_degree(node) == 0
                ]

                if leaves:
                    path = a_star(graph, start, leaves[0])
                    if path:
                        st.write(" → ".join(path))
                    else:
                        st.write("No path found.")

            else:
                tree = {
                    "value": 0,
                    "children": [
                        {"value": 4, "children": [{"value": 5}, {"value": 2}]},
                        {"value": 3, "children": [{"value": 3}, {"value": 6}]}
                    ]
                }

                if algorithm == "Minimax":
                    score, visited = minimax(tree, 0, True)
                else:
                    score, visited = alpha_beta(tree, 0, True)

                st.write("Best Decision Score:", score)
                st.write("Nodes Evaluated:", visited)

            st.markdown("### 🌳 Scenario Tree")
            show_tree(graph)

            st.markdown("### 📊 Benefits & Risks")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### 🟢 Potential Benefits")
                for benefit in analysis["benefits"]:
                    st.success(benefit)

            with col2:
                st.markdown("#### 🔴 Potential Risks")
                for risk in analysis["risks"]:
                    st.warning(risk)

            report = f"""
WHAT IF? AI CONSEQUENCE SIMULATOR

Question: {question}
Algorithm: {algorithm}

Answer:
{analysis["answer"]}

Benefits:
{analysis["benefits"]}

Risks:
{analysis["risks"]}

Branches:
{analysis["branches"]}
"""

            st.download_button(
                "📥 Download Simulation Report",
                report,
                file_name="WhatIf_Report.txt"
            )

            st.info("These are possible outcomes, not guaranteed predictions.")