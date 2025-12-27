from agno.agent import Agent
from agno.models.openai import OpenAIChat


def create_agent(session_id: str) -> Agent:
    """
    Agno-native session handling:
    - session_id drives history persistence
    - history is automatically fetched and appended
    - no custom memory layer required
    """

    return Agent(
        name="document-qa-agent",
        model=OpenAIChat(
            id="gpt-4o-mini"),
        session_id=session_id,

        # --- History handling ---
        add_history_to_context=True,
        num_history_messages=10,

        # Optional but useful
        enable_session_summaries=False,

        # Streaming enabled
        stream=True,

        instructions=(
            "You are a document QA assistant. "
            "Answer using uploaded documents when relevant. "
            "If the document is insufficient, say so clearly."
        ),
    )
