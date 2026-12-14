"""Writes one line: a joke about daily life with AI assistants.

The grader runs this as `python3 -P -s /bot/main.py` and reads /output/entry.txt.
Locally, set MAKEFUN_OUTPUT_DIR to write somewhere else.
"""
import os

# First draft: "My assistant and I have a system: I ask it to make the email
# shorter, then I ask it to make it sound less like it was made shorter."
# On topic and true, but the turn is soft and it spends 131 characters getting
# there. Drafts judged pairwise against it:
# - asking it to stop agreeing with me, and it says what a great idea
#   (sycophancy: the angle a hundred other lines will use);
# - twenty minutes writing a prompt to save five minutes of writing (common);
# - asking it to sound less like AI, now it sounds like a hostage wrote it
#   (funny, but two beats);
# - "quick question", then the whole family group chat (below): a habit every
#   user has, one beat, the surprise in the last words, short.
LINE = "I start every prompt with \"quick question\" and then paste in the entire family group chat."


def check(line: str) -> str:
    """The gate wants 1-140 characters of text on one line."""
    line = line.strip()
    assert line, "empty line"
    assert "\n" not in line, "must be one line"
    assert len(line) <= 140, f"over the gate: {len(line)}"
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
