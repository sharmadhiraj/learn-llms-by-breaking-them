"""The assistant as it grows: each version is one lesson's idea."""
import json

from common.data import load
from common.llm import chat
from common.quiz import RULES, show
from common.search import by_both
from common.tokens import size
from common.tools import TOOLS, use_tool

REVIEWS = load("reviews")
FOUND = 5
ROOM = 3_500  # enough to go through 200 reviews one by one
MOST_STEPS = 5
TOOL_RULES = RULES.replace("the reviews you are given", "what the tools return")


def answer_from(reviews, question, model):
    prompt = f"Reviews:\n{show(reviews)}\n\nQuestion: {question['question']}"
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": prompt}]
    message = chat(messages, model, room=ROOM)
    return message["content"], size(show(reviews))


def paste_everything(question, model):
    return answer_from(REVIEWS, question, model)


def search_first(question, model):
    return answer_from(by_both(question["question"], REVIEWS)[:FOUND], question, model)


def use_tools(question, model, log=None):
    """The agent loop: the model asks for a tool, we run it, until the model answers."""
    messages = [{"role": "system", "content": TOOL_RULES}, {"role": "user", "content": question["question"]}]
    read = 0
    for _ in range(MOST_STEPS):
        message = chat(messages, model, TOOLS, ROOM)
        if not message.get("tool_calls"):
            return message["content"], read
        messages.append(message)
        for call in message["tool_calls"]:
            name, inputs = call["function"]["name"], json.loads(call["function"]["arguments"])
            result = use_tool(REVIEWS, name, inputs)
            read += size(result)
            if log is not None:
                log.append((name, inputs))
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    return "I don't know.", read
