"""Remembers slow results in saved/, so lessons replay with nothing installed."""
import json
import os
from pathlib import Path

SAVED = Path(__file__).parent.parent / "saved"


def remember(name, texts, compute):
    """One value per text. Only texts not seen before are computed."""
    file = SAVED / f"{name}.json"
    known = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    missing = [text for text in dict.fromkeys(texts) if text not in known]
    if missing:
        known |= zip(missing, compute(missing))
        rows = ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}"
                          for k, v in known.items())
        half_done = file.with_suffix(f".{os.getpid()}.tmp")
        half_done.write_text("{\n" + rows + "\n}\n", encoding="utf-8")
        half_done.replace(file)
    return [known[text] for text in texts]
