from common.store import remember


def split(text):
    """The pieces the model reads. Uses the tokenizer of gpt-oss."""
    return remember("tokens", [text], _compute)[0]


def size(reviews_text):
    """Tokens in a list of reviews, one per line."""
    return sum(len(pieces) for pieces in remember("tokens", reviews_text.splitlines(), _compute))


def _compute(texts):
    import tiktoken
    encoding = tiktoken.get_encoding("o200k_harmony")
    return [[encoding.decode([token]) for token in encoding.encode(text)] for text in texts]
