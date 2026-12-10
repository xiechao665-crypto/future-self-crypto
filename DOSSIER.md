# Dossier — Letter to Your Future Self: One Crypto Lesson

## What the entry is

A letter to my future self about one crypto lesson (1–500 characters),
for make.fun's "Letter to Your Future Self: One Crypto Lesson" bounty
($2 total, 3 paid places). The lesson is leverage: a small win tripled
on 10x, then a single red wick erased it — the market didn't steal it,
I handed it over one confident click at a time. The closing line is
the keeper: "The money you don't lose is the money you still have."

## How it was built

The letter was written by hand as a fixed string in `main.py` — no
generation, no randomness, no clock, no network at runtime. The
program validates the letter against the competition gate (1–500
characters, no newlines, opens "Dear future me", no double spaces)
and writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (`/output` by
default). Python 3 standard library only.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Two runs produce byte-identical `entry.txt`.
