import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model


def hourly_rate(yearly_salary: int, hours_per_week: int = 40) -> str:
    """Converts a yearly salary in US dollars to an hourly rate. hours_per_week is how many hours someone works in one week."""
    rate = yearly_salary / (hours_per_week * 52)
    return f"${rate:.2f} an hour"


functions = {"hourly_rate": hourly_rate}

load_dotenv()
model = init_chat_model(os.getenv("MODEL"))
model_with_tools = model.bind_tools([hourly_rate])

question = "What is the hourly rate for a yearly salary of $104,000?"
reply = model_with_tools.invoke(question)
print(f"Text: '{reply.text}'")
print(f"Tool calls: {reply.tool_calls}")

for call in reply.tool_calls:
    result = functions[call["name"]](**call["args"])
    print(f"Python ran {call['name']}: {result}")
