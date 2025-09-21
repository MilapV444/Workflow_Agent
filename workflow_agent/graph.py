"""
graph.py
---------
Defines the workflow agent's conversation flow using LangGraph.
The agent can call tools (summarizer, task creator, email draft) based on the user query.
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import ToolNode
from workflow_agent.tools import workflow_tools

# Step 1: Define the state schema
class WorkflowState(TypedDict):
    query: str
    response: str

# Step 2: Initialize the LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# Step 3: Node - Classify and respond
def agent_node(state: WorkflowState) -> WorkflowState:
    """
    The agent decides whether to answer directly or call a tool.
    """
    query = state["query"]

    # For now, we just pass the query to the LLM directly
    response = llm.invoke(f"User query: {query}\nAnswer or suggest a tool if needed.")
    return {"query": query, "response": response.content}

# Step 4: Build the graph
def build_graph():
    graph = StateGraph(WorkflowState)

    # Add nodes
    graph.add_node("agent", agent_node)            # LLM reasoning node
    graph.add_node("tools", ToolNode(workflow_tools))  # Tools node

    # Set entrypoint
    graph.set_entry_point("agent")

    # Edges
    graph.add_edge("agent", "tools")  # Agent can decide to call tools
    graph.add_edge("tools", "agent")  # Tools return to agent
    graph.add_edge("agent", END)      # Agent can end conversation

    return graph.compile()