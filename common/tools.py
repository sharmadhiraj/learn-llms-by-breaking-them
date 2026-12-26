"""What the model may ask for. Our code does the work, the model only names a tool and its inputs."""
from common.quiz import show
from common.search import by_both

TOPICS = ["sound_delay", "battery", "downloads", "ads", "login", "crash", "sleep_timer", "android_auto", "price",
          "praise"]
VERSIONS = ["4.0", "4.1", "4.2", "4.3"]


def describe(name, description, inputs):
    parameters = {"type": "object", "properties": inputs, "required": list(inputs), "additionalProperties": False}
    return {"type": "function", "function": {"name": name, "description": description, "parameters": parameters}}


TOOLS = [
    describe("search_reviews", "Finds the 5 reviews closest to a query. Use it for details, never for counting.", {
        "query": {"type": "string", "description": "What to look for, e.g. battery overnight"},
    }),
    describe("count_reviews", "Counts all reviews that match every filter. Use it for any how many question.", {
        "topic": {"type": "string", "enum": ["any", *TOPICS]},
        "version": {"type": "string", "enum": ["any", *VERSIONS]},
        "stars": {"type": "string", "enum": ["any", "1", "2", "3", "4", "5"]},
    }),
]


def search_reviews(reviews, query):
    return show(by_both(query, reviews)[:5])


def count_reviews(reviews, **filters):
    wanted = {field: value for field, value in filters.items() if value != "any"}
    return str(sum(all(str(review[field]) == value for field, value in wanted.items()) for review in reviews))


def use_tool(reviews, name, inputs):
    tools = {"search_reviews": search_reviews, "count_reviews": count_reviews}
    if name not in tools:
        return f"There is no tool called {name}."
    try:
        return tools[name](reviews, **inputs)
    except (TypeError, KeyError) as problem:
        return f"Wrong inputs: {problem}"
