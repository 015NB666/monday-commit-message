"""The Monday Morning Commit Message entry for make.fun.

Writes one sentence — in the voice of a git commit message, explaining
why production broke on Monday morning — to /output/entry.txt. The line
is stored in entry.txt next to this file and copied verbatim, so two
runs produce byte-identical output.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the line if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 200 characters, not only whitespace,
    and a single line — the commit message is one sentence, so a
    newline would break the format. The check runs on every invocation,
    so a bad entry.txt fails loudly instead of submitting a bad line.
    A commit message that reads like a real log line scores better
    than a plain sentence, so the entry keeps the "fix:" prefix and
    names the cause, not just the symptom.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, over the 200 limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
