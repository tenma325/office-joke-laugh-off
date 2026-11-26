#!/usr/bin/env python3
"""Entry for make.fun: One-Line Office Joke Laugh-Off.

The entry is a single one-line joke about office life, and
its subject is the daily standup, the fifteen-minute meeting
whose entire script is known in advance. Nine people attend,
nine people say they have no blockers, and every one of them
is visibly blocked, which is why the meeting needs fifteen
minutes: the denials are delivered at a professional pace.
The joke is built on something anyone who has survived a
standup recognises instantly, with the punchline at the end
where a punchline belongs.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Our standup takes fifteen minutes because that's how long "
    "nine people need to say 'no blockers' while visibly blocked."
)

# Attendance is mandatory, honesty is a stretch goal, and the
# meeting could have been a shrug in a group chat, or one
# calendar invite titled 'we are stuck, pass it on'.
PEOPLE_IN_STANDUP = 9


def render_entry() -> str:
    """Return the joke exactly as it will be told."""
    return ENTRY_TEXT


def one_line_office_joke(text: str) -> bool:
    """Confirm the joke stays a single line of office humour."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_office_joke(text), "the joke must fit in one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
