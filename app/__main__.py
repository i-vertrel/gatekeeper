import json
from pathlib import Path
from .policy import route


def main():
    rows = json.loads((Path(__file__).resolve().parents[1] / "queue.json").read_text())
    print("ACCESS REQUESTS   /   All pending")
    for row in rows:
        desk, reason = route(row)
        print(f"{row['id']}   {desk:10}  {reason}")


if __name__ == "__main__":
    main()
