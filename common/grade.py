"""Grades an answer with plain rules, no second model."""
import re

NOT = r"(don't|do not|doesn't|does not|didn't|did not|can't|cannot|couldn't|could not)"
DECLINES = re.compile(
    # The speaker does not know: "I don't have access", "I'm unable to determine"
    rf"\bI (\w+ )?{NOT} (\w+ )?(know|have|find|see|determine|tell|say|answer|confirm|access|provide|identify)\b"
    r"|\b(I'm|I am) (not (sure|aware|able)|unable)\b"
    # The reviews do not say
    rf"|\breviews? (\w+ )?{NOT} (\w+ )?(say|mention|specify|state|include|provide|identify|name|indicate|contain|reveal|disclose)\b"
    # The information does not exist
    r"|\bno (\w+ ){0,2}(information|info|data|details|evidence|mention|record|reviews?)\b"
    r"|(\bnot|n't) (been )?(\w+ )?(available|specified|mentioned|disclosed|stated|provided|known|announced)\b",
    re.IGNORECASE,
)


def contains(answer, accepted):
    return re.search(rf"(?<![\w.]){re.escape(accepted)}(?!\w|\.\d)", answer, re.IGNORECASE) is not None


def plain(answer):
    for fancy, simple in {"’": "'", "\u2011": "-", "\u2010": "-", "\u202f": " ", "\u00a0": " ", "*": ""}.items():
        answer = answer.replace(fancy, simple)
    return answer


def grade(question, answer):
    """right, declined, made up, wrong (a count) or no answer. Declining is the right answer when the reviews do not say."""
    if not answer:
        return "no answer"
    answer = plain(answer)
    if any(contains(answer, accepted) for accepted in question["accepted"]):
        return "right"
    if DECLINES.search(answer):
        return "right" if question["kind"] == "unanswerable" else "declined"
    return "wrong" if question["kind"] == "count" else "made up"
