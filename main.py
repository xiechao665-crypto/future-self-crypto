# Letter to Your Future Self: One Crypto Lesson — a letter to my
# future self about one crypto lesson.
#
# A tiny program for make.fun's "Letter to Your Future Self: One
# Crypto Lesson" bounty. It writes a short letter (1-500 characters)
# to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR): a personal letter
# about the one lesson leverage taught me the hard way — a 10x
# position tripled, then a single red wick erased it, and the
# market didn't steal it, I handed it over.
#
# The letter is a fixed string on purpose: the competition runs the
# program twice and expects the same entry both times, so there is
# no randomness, no clock and no model call at runtime. Python 3
# standard library only.

import os

# The lesson: 10x leverage. A small win tripled in minutes, then one
# red wick took it all back before I could blink. The market didn't
# steal it — I handed it over, one confident click at a time.
LETTER = (
    "Dear future me, remember the night you tripled a small win "
    "with 10x leverage, then watched one red wick erase it before "
    "you could blink. "
    "The market didn't steal it — you handed it over, one confident "
    "click at a time. "
    "Next time the chart screams 'now or never,' walk away. "
    "The money you don't lose is the money you still have."
)


def main() -> None:
    # Check the letter against the competition gate before writing
    # it: between 1 and 500 characters, and no stray newlines inside
    # the entry. It must also open as a letter to the future self and
    # contain no double spaces from the line joins. Failing loudly
    # here beats handing in an entry the gate refuses.
    if "\n" in LETTER or not 1 <= len(LETTER) <= 500:
        raise SystemExit(f"letter breaks the gate: {len(LETTER)} chars")
    if not LETTER.startswith("Dear future me"):
        raise SystemExit("letter must open as a letter to the future self")
    if "  " in LETTER or LETTER != LETTER.strip():
        raise SystemExit("letter has stray spacing")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LETTER + "\n")


if __name__ == "__main__":
    main()
