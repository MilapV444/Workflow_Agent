class ConversationMemory:
    """Simple conversation memory for storing interactions"""

    def __init__(self):
        self.history = []

    def add(self, user_input: str, agent_output: str):
        self.history.append(f"User: {user_input}")
        self.history.append(f"Agent: {agent_output}")

    def get_history(self):
        return "\n".join(self.history)

    def clear(self):
        self.history = []