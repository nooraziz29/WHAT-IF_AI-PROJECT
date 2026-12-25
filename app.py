import streamlit as st
import networkx as nx

from whatif.algorithms import bfs, dfs, a_star, minimax, alpha_beta
from whatif.agents import evaluate_stakeholders
from whatif.ai_engine import generate_analysis
from whatif.visuals import show_tree


st.set_page_config(
    page_title="WHAT IF? | AI Simulator",
    page_icon="🔮",
    layout="wide"
)


# PROFESSIONAL DESIGN

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #080B18;
    color: #F4F2FF;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, label {
    color: #F4F2FF !important;
}

.hero {
    padding: 45px 20px;
    text-align: center;
    border: 1px solid #39315F;
    border-radius: 25px;
    background: linear-gradient(130deg, #17132F, #111B36, #281441);
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 65px;
    font-weight: 800;
    letter-spacing: -3px;
    background: linear-gradient(90deg, #FFFFFF, #C5A4FF, #8495FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #B9B5D4 !important;
    font-size: 16px;
}

.tag {
    color: #C5A4FF;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
}

.section-title {
    font-size: 24px;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 15px;
}

.card {
    background: linear-gradient(145deg, #191E38, #111629);
    border: 1px solid #343858;
    border-radius: 17px;
    padding: 22px;
    margin-bottom: 15px;
    min-height: 120px;
}

.card h3 {
    color: #C5A4FF !important;
    font-size: 18px;
}

.card p {
    color: #BEC2D8 !important;
    font-size: 14px;
}

.stTextArea textarea {
    background: #11172C !important;
    color: white !important;
    border: 1px solid #6550A5 !important;
    border-radius: 15px !important;
    font-size: 16px;
}

.stButton > button {
    background: linear-gradient(100deg, #7547E8, #A34DDB);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 13px 20px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover {
    border: 1px solid #D2B9FF;
    box-shadow: 0 0 22px #7547E866;
}

[data-testid="stSidebar"] {
    background: #101426;
    border-right: 1px solid #30304E;
}

[data-testid="stMetric"] {
    background: #171C34;
    border: 1px solid #343858;
    padding: 16px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: #C4A5FF;
}

hr {
    border-color: #303858;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# HEADER

st.markdown("""
<div class="hero">
    <div class="tag">INTELLIGENCE • DECISIONS • POSSIBILITIES</div>
    <h1>WHAT IF?</h1>
    <p>THE AI CONSEQUENCE SIMULATOR</p>
    <p>Explore possibilities. Discover outcomes. Understand decisions.</p>
</div>
""", unsafe_allow_html=True)


# SIDEBAR

with st.sidebar:

    st.markdown("## 🔮 WHAT IF?")
    st.caption("AI Decision Intelligence Platform")

    st.divider()

    st.markdown("### ⚙️ Simulation Settings")

    algorithm = st.selectbox(
        "Select AI Algorithm",
        ["BFS", "DFS", "A*", "Minimax", "Alpha-Beta Pruning"]
    )

    depth = st.slider(
        "Scenario Depth",
        1,
        4,
        3
    )

    st.divider()

    st.markdown("### About Project")

    st.caption(
        "An educational AI decision support system "
        "that explores possible decision outcomes."
    )


# QUESTION INPUT

st.markdown(
    '<div class="section-title">✦ Explore a Possibility</div>',
    unsafe_allow_html=True
)

st.write(
    "What decision or situation would you like to explore?"
)

question = st.text_area(
    "Your Question",
    placeholder="Example: What if I start dancing instead of studying?",
    height=120,
    label_visibility="collapsed"
)

st.caption(
    "Explore questions about education, career, business, hobbies and more."
)

run = st.button(
    "✦  RUN SIMULATION",
    use_container_width=True
)


# SIMULATION

if run:

    if len(question.strip()) < 5:

        st.warning("Please enter a complete question.")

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

            benefits = analysis["benefits"]

            risks = analysis["risks"]


            # SUCCESS

            st.success("Simulation completed successfully!")


            # QUESTION RESULT

            st.markdown(
                '<div class="section-title">📌 Your Question</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="card"><h3>{question}</h3></div>',
                unsafe_allow_html=True
            )


            # ANALYSIS

            st.markdown(
                '<div class="section-title">🧠 AI Analysis</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="card"><p>{analysis["answer"]}</p></div>',
                unsafe_allow_html=True
            )


            # STAKEHOLDERS

            st.markdown(
                '<div class="section-title">👥 Stakeholder Perspectives</div>',
                unsafe_allow_html=True
            )

            columns = st.columns(len(agents))

            for i, (name, detail) in enumerate(agents.items()):

                with columns[i]:

                    st.markdown(
                        f'''
                        <div class="card">
                            <h3>{name}</h3>
                            <p>{detail}</p>
                        </div>
                        ''',
                        unsafe_allow_html=True
                    )


            # ALGORITHM

            st.markdown(
                '<div class="section-title">⚙️ Algorithm Results</div>',
                unsafe_allow_html=True
            )

            st.metric("Selected Algorithm", algorithm)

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

                    try:

                        path = a_star(graph, start, leaves[0])

                        if path:
                            st.write(" → ".join(path))
                        else:
                            st.write("No path found.")

                    except nx.NetworkXNoPath:

                        st.warning("No path found for this search.")


            else:

                tree = {
                    "value": 0,
                    "children": [
                        {
                            "value": 4,
                            "children": [
                                {"value": 5},
                                {"value": 2}
                            ]
                        },
                        {
                            "value": 3,
                            "children": [
                                {"value": 3},
                                {"value": 6}
                            ]
                        }
                    ]
                }

                if algorithm == "Minimax":

                    score, visited = minimax(tree, 0, True)

                else:

                    score, visited = alpha_beta(tree, 0, True)

                st.metric("Decision Score", score)

                st.metric("Nodes Evaluated", visited)

                st.caption(
                    "Minimax and Alpha-Beta currently use a "
                    "demonstration decision tree."
                )


            # SCENARIO TREE

            st.markdown(
                '<div class="section-title">🌳 Scenario Visualization</div>',
                unsafe_allow_html=True
            )

            show_tree(graph)


            # BENEFITS AND RISKS

            st.markdown(
                '<div class="section-title">📊 Benefits & Risks</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    '<div class="card"><h3>🟢 Potential Benefits</h3></div>',
                    unsafe_allow_html=True
                )

                for benefit in benefits:

                    st.success(benefit)


            with col2:

                st.markdown(
                    '<div class="card"><h3>🔴 Potential Risks</h3></div>',
                    unsafe_allow_html=True
                )

                for risk in risks:

                    st.warning(risk)


            # REPORT

            report = f"""
WHAT IF? - AI CONSEQUENCE SIMULATOR

QUESTION:
{question}

ANALYSIS:
{analysis["answer"]}

SELECTED ALGORITHM:
{algorithm}

BENEFITS:
{benefits}

RISKS:
{risks}

SCENARIO BRANCHES:
{analysis["branches"]}
"""

            st.divider()

            st.download_button(
                label="📥 Download Simulation Report",
                data=report,
                file_name="WhatIf_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

            st.info(
                "These are possible outcomes, not guaranteed predictions."
            )


# FOOTER

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <h3 style="color:#C5A4FF;">WHAT IF?</h3>
        <p style="color:#9298B5;">
        Explore possibilities. Think beyond the present.
        </p>
        <p style="color:#777E9C; font-size:12px;">
        AI Consequence Simulator | Educational Project
        </p>
    </div>
    """,
    unsafe_allow_html=True
)