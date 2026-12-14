"""The Honest Excuse: one line a boss might actually accept.

The confession is the twist: the work was finished, and withheld on
purpose, because last time finishing early was rewarded with someone
else's backlog. The line is composed from its two beats so the setup
and the turn can be revised independently.
"""

import os
from pathlib import Path

# Beat one: the apology that is really an admission. The precise time
# is what makes it sound remembered rather than invented, and "sat on
# it" confesses the withholding instead of hiding behind a delay.
ADMISSION = "Sorry — it was ready Tuesday at 4:07, but I sat on it."

# Beat two: the turn, kept as cause and cost so each can be tightened
# on its own. The excuse implicates the boss in the same breath it
# apologises to them: finishing early was punished, fast.
CAUSE = "Last time I delivered early"
COST = "you gave me Dan's backlog by lunch"


def compose_line() -> str:
    turn = f"{CAUSE}, {COST}."
    return f"{ADMISSION} {turn}"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(compose_line() + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
