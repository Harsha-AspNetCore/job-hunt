from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.state import CompiledStateGraph

from tools import (
    days_until,
    get_job_details,
    match_resume,
    search_jobs,
    shortlist_job,
    today,
)

SYSTEM_PROMPT = """You are a job hunt assistant for one job seeker, whose resume the tools can read.
Use search_jobs to find jobs, and get_job_details for one job's skills, deadline and description.
Use match_resume to compare a job with the resume.
Use shortlist_job only when the user asks to save or shortlist a job.
Answer only from the tool results, and keep your answers short."""


def build_agent(
    model_name: str, memory: InMemorySaver | None = None
) -> CompiledStateGraph:
    """Builds the Job Hunt Agent on the given model, with its tools and an optional memory."""
    model = init_chat_model(model_name)
    tools = [
        today,
        days_until,
        search_jobs,
        get_job_details,
        match_resume,
        shortlist_job,
    ]
    return create_agent(
        model, tools=tools, system_prompt=SYSTEM_PROMPT, checkpointer=memory
    )


def show_steps(messages: list) -> None:
    """Prints every message of a run, with the tool calls that the model asked for."""
    for message in messages:
        print(f"[{message.type}] {message.text}")
        if message.type == "ai":
            for call in message.tool_calls:
                print(f"    asks for {call['name']} with {call['args']}")


def last_turn(messages: list) -> list:
    """Returns the user's latest question and every message after it."""
    start = 0
    for index, message in enumerate(messages):
        if message.type == "human":
            start = index
    return messages[start:]
