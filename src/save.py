import json
from pathlib import Path


def save(name, data):
    path = Path(__file__).resolve().parent.parent / "results" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )