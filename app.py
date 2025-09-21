"""
app.py
-------
Streamlit web app for the Workflow Agent.
Run it with:  streamlit run app.py
"""

import streamlit as st
from dotenv import load_dotenv
from workflow_agent.graph import build_graph

# Load environment variables
load_dotenv()

# Initialize the graph
graph = build_graph()

# Streamlit UI
st.set_page_config(page_title="Workflow Agent", page_icon="🤖", layout="centered")
st.title("🤖 Workflow Agent")
st.write("Ask me to **summarize, analyze, or synthesize** information.")

# Chat input/output
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    role = "🧑 You" if msg["role"] == "user" else "🤖 Agent"
    st.markdown(f"**{role}:** {msg['content']}")

# Input box
user_input = st.chat_input("Type your query here...")
if user_input:
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Run the graph
    state = {"query": user_input, "response": ""}
    result = graph.invoke(state)
    agent_response = result["response"]

    # Save agent message
    st.session_state.messages.append({"role": "agent", "content": agent_response})

    # Display agent message
    st.markdown(f"**🤖 Agent:** {agent_response}")