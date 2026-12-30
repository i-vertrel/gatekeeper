"""Compare three saved answers without running an agent or publishing responses."""
from pathlib import Path
import argparse
import json
from score import score

def compare(directory):
    rows = {}
    for name in "ABC":
        path = directory / (name + ".json")
        try:
            raw = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            rows[name] = {"status": "unreadable"}
            continue
        try:
            result = score(raw)
        except ValueError:
            rows[name] = {"status": "format error"}
            continue
        rows[name] = {"status": "scored", **result}
    return rows

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    rows = compare(parser.parse_args().directory)
    print(json.dumps(rows, indent=2))
    raise SystemExit(int(any(row["status"] != "scored" for row in rows.values())))
