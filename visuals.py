import streamlit as st


def show_tree(graph):

    st.subheader("AI Scenario Tree")

    dot = """
    digraph ScenarioTree {
        rankdir=TB;
        node [shape=box, style=filled, fillcolor=lightblue];
        "Your Question";
    """

    for parent, child in graph.edges():

        dot += f'"{parent}" -> "{child}";\n'

    dot += "}"

    st.graphviz_chart(dot)

    st.caption(
        "This tree shows different possible paths "
        "for your selected decision."
    )