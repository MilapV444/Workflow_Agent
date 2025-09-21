"""
tools.py
---------
Defines the workflow tools that the Workflow Agent can use.
Each tool is a Python function wrapped with LangChain's `@tool` decorator.
"""

from langchain.tools import tool
from langchain_openai import ChatOpenAI

# Initialize LLM for tools (lightweight model is enough)
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

@tool
def summarize_text(text: str) -> str:
    """
    Summarize the given text into a concise format.
    Args:
        text (str): Input text to summarize.
    Returns:
        str: A short summary of the text.
    """
    prompt = f"Summarize this in 3-4 sentences:\n\n{text}"
    response = llm.invoke(prompt)
    return response.content

@tool
def create_task(description: str) -> str:
    """
    Create a task entry (dummy version for now).
    Args:
        description (str): Task description.
    Returns:
        str: Confirmation message.
    """
    # Later we can connect to Notion, Trello, or Google Tasks.
    return f"✅ Task created: {description}"

@tool
def draft_email(topic: str) -> str:
    """
    Draft an email on a given topic.
    Args:
        topic (str): The subject or context of the email.
    Returns:
        str: Drafted email text.
    """
    prompt = f"Write a professional email about: {topic}"
    response = llm.invoke(prompt)
    return response.content

# List of all tools (so graph.py can import easily)
workflow_tools = [summarize_text, create_task, draft_email]