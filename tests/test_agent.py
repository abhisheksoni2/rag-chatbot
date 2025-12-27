from app.agent import create_agent
from agno.agent import Agent


def test_agent_creation():
    agent = create_agent("test-session")
    assert isinstance(agent, Agent)
