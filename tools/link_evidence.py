"""Build a README index from links the repository owner selects. No network calls."""
from pathlib import Path
import re
import subprocess

START = "<!-- gatekeeper-records -->"
END = "<!-- /gatekeeper-records -->"
FIELDS = [
    ("Planning decision", "issues"),
    ("Policy change and enforcement", "pull"),
    ("Review finding and response", "pull"),
    ("Human merge decision", "pull"),
    ("Verification run", "actions/runs"),
    ("Tool permissions", "issues"),
    ("Untrusted notes", "pull"),
    ("Reviewer assignment", "issues"),
    ("Cloud agent proposal", "pull"),
    ("Evaluation results", "pull"),
    ("Recovery and release evidence", "issues"),
    ("Hosted review", "actions/runs"),
]


def repo_url(origin):
    match = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)([\w.-]+/[\w.-]+)", origin)
    if not match:
        raise ValueError("Expected a GitHub.com HTTPS or SSH origin without credentials.")
    name = match[1].removesuffix(".git")
    if any(x in ("", ".", "..") for x in name.split("/")):
        raise ValueError("Invalid repository name.")
    return "https://github.com/" + name


def valid(url, repo, kind):
    suffix = r"(?:#(?:issuecomment-|discussion_r|pullrequestreview-)\d+)?" if kind != "actions/runs" else ""
    return bool(re.fullmatch(re.escape(repo + "/" + kind + "/") + r"[1-9]\d*" + suffix, url, re.I))


def build(original, repo, ask=input):
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Keep the two README evidence markers intact.")
    before, tail = original.split(START)
    existing, after = tail.split(END)
    rows = []
    for label, kind in FIELDS:
        previous = re.search(r"\| " + re.escape(label) + r" \| \[Open\]\(([^)]+)\)", existing)
        old = previous[1] if previous else ""
        while True:
            answer = ask(f"{label} ({kind}) [{old}]: ").strip()
            url = "" if answer == "-" else answer or old
            if not url or valid(url, repo, kind):
                break
            print(f"Use a {repo}/{kind}/NUMBER link or a comment link on the same item.")
        if url:
            rows.append(f"| {label} | [Open]({url}) |")
    if not rows:
        raise ValueError("No links selected. README unchanged.")
    return before + START + "\n\n| Project record | GitHub |\n|---|---|\n" + "\n".join(rows) + "\n\n" + END + after


def main():
    path = Path("README.md")
    if not Path("POLICY.md").is_file() or not (Path.cwd() / "tools/link_evidence.py").samefile(__file__):
        raise ValueError("Run from the Gatekeeper root.")
    origin = subprocess.check_output(["git", "remote", "get-url", "origin"], text=True).strip()
    repo = repo_url(origin)
    print("Local README only. Verify every link yourself.", repo)
    print("Paste one URL per prompt. Enter keeps or skips. A single - removes a row.")
    original = path.read_text(encoding="utf-8")
    revised = build(original, repo)
    print(revised.split(START)[1].split(END)[0])
    if revised != original and input("Write this table to README.md? Type yes: ").strip() == "yes":
        if path.read_text(encoding="utf-8") != original:
            raise ValueError("README changed during review. Run again.")
        path.write_text(revised, encoding="utf-8")
        print("Review git diff before staging.")
    else:
        print("No change.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, EOFError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc))
