from collections.abc import Iterator
from app.agent import create_agent


def token_generator(
    session_id: str,
    prompt: str,
    document: str | None = None,
) -> Iterator[str]:
    agent = create_agent(session_id=session_id)

    if document:
        agent.session_state = {"document": document}
        agent.add_session_state_to_context = True

    for chunk in agent.run(prompt):
        if chunk.content:
            yield chunk.content
