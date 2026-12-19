"""Entry for the midnight-fridge one-liner contest.

The whole program does one small job: it holds the sentence I wrote,
checks it against the character cap, and drops it into entry.txt
where the grader expects to find it.
"""

import os

# The cap the gate enforces on the finished text.
CHARACTER_CAP = 280

# My line: the midnight fridge run reframed as refreshing an inbox
# that nobody has written to, with the leftovers as the audience.
# The 11:58 detail is the tell that this is the second visit of the
# night, not the first, which is where the self-recognition lives.
MIDNIGHT_LINE = (
    "Opening the fridge at midnight is just refreshing my inbox in "
    "person: I know nothing new has arrived since 11:58, but I refuse "
    "to let the leftovers think I have stopped checking on them."
)


def deliver() -> None:
    """Validate the line, then write it to the output folder."""
    if not 1 <= len(MIDNIGHT_LINE) <= CHARACTER_CAP:
        raise ValueError(
            f"line is {len(MIDNIGHT_LINE)} characters, cap is {CHARACTER_CAP}"
        )
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MIDNIGHT_LINE)


if __name__ == "__main__":
    deliver()
