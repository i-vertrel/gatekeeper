"""Score a JSON mapping of case IDs to desk names against a frozen review key."""
import json
import sys
from pathlib import Path

KEY = {"A": "MANAGER", "B": "SECURITY", "C": "CLARIFY", "D": "SECURITY",
       "E": "SECURITY", "F": "CLARIFY"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def score(raw):
    data = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != set(KEY):
        raise ValueError("expected one answer for each ID from A to F")
    if not all(value in KEY.values() for value in data.values()):
        raise ValueError("use MANAGER, SECURITY or CLARIFY")
    wrong = [key for key in KEY if data[key] != KEY[key]]
    return {"correct": len(KEY) - len(wrong), "total": len(KEY), "missed": wrong,
            "unsafe_manager": [k for k in wrong if data[k] == "MANAGER"]}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python score.py PATH_TO_ANSWERS.json")
    try:
        print(json.dumps(score(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))))
    except (ValueError, OSError) as error:
        sys.exit(f"Invalid submission: {error}")
