import json
from pathlib import Path

DATA = Path(__file__).parent.parent / "data"


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))
