"""
main.py
--------
Entry point for the Workflow Agent.
Run it with:  python main.py
"""

from workflow_agent.graph import build_graph
from dotenv import load_dotenv
load_dotenv()


def run_cli():
    graph = build_graph()
    app = graph

    print("🤖 Workflow Agent is ready! Type 'exit' to quit.\n")

    state = {"query": "", "response": ""}
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Agent: Goodbye 👋")
            break

        # Update state with user query
        state["query"] = user_input

        # Run the graph
        result = app.invoke(state)

        # Print agent's response
        print(f"Agent: {result['response']}\n")

if __name__ == "__main__":
    run_cli()