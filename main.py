"""The Funniest One-Line Late Excuse — make.fun entry.

Pure Python standard library. Writes one line, a single-sentence
excuse for being late, to /output/entry.txt. Deterministic: the
same line on every run, no randomness, no network, no input files.

The line (94 characters, gate is 1-160) was picked from the
candidates in DRAFTS.md: a small courtesy escalates by a specific
count (one person, then forty) into an unpaid job, and the deadpan
closing phrase "basically staff" lands the joke in the final words.
It avoids the traffic/alarm/dog cliches the judge brief warns
against and sounds like something said out loud to a boss or friend.
"""

import os

LINE = (
    "Sorry I'm late — I held the door for one person, and forty "
    "people later I was basically staff."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One sentence of 1-160 characters of UTF-8 text, not only
    whitespace — if a future edit breaks the gate, fail loudly
    instead of silently entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 160, "must fit the 1-160 character gate"
    assert line.strip(), "must not be only whitespace"
    # Single sentence: exactly one sentence-ending full stop, at the end.
    assert line.endswith(".") and line.count(".") == 1, "one sentence only"
    # The joke's anchors: the small courtesy, the specific escalation
    # count, and the deadpan closing job title. Keep all three if the
    # line is ever edited.
    assert "held the door for one person" in line, "keep the courtesy"
    assert "forty people later" in line, "keep the escalation count"
    assert line.endswith("basically staff."), "keep the closing title"
    # Revision after a local run: also guard the encoded size and
    # spacing, so a stray double space or an over-long UTF-8 form
    # can never slip into the submitted line unnoticed.
    assert "  " not in line, "no double spaces"
    assert len(line.encode("utf-8")) <= 160, "UTF-8 form fits the gate"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
