from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    """Defines the state of the Workflow Automation Agent"""
    query: str                  # User query
    intent: Optional[str]        # Classified intent (email, task, schedule, summary)
    history: List[str]           # Conversation history
    result: Optional[str]        # Final response