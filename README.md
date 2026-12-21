# Text From Dad

[![make.fun bounty](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Nebulanime/dad-text-1221/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Nebulanime/dad-text-1221/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)

A single dad text, written by a tiny deterministic Python program:

> Call me when you can. Nothing's wrong, I just found the good flashlight and want witnesses.

## Why this text

Every dad text starts with the same small alarm — "call me when you
can" — which reads like an emergency. This one defuses it in the very
next breath ("Nothing's wrong") and then reveals the real occasion:
he found the good flashlight, the one that has been missing for years
and that nobody else was allowed to touch, and he wants witnesses to
the triumph. Urgency, reassurance, and a proudly trivial domestic
victory in one line — the whole genre in miniature, comfortably under
the 160-character limit.

## Usage

```sh
python3 main.py
```

This validates the entry (non-empty, at most 160 characters, exactly
one line, no leading/trailing whitespace) and writes it, with no
trailing newline, to `/output/entry.txt`, creating `/output` first if
needed. Python standard library only; no arguments, no input, same
output every run.

**Output:** `/output/entry.txt` contains only the quoted text above —
one line, UTF-8, no trailing newline — so it can be read back verbatim.

## Strategy

- **Recognition over novelty:** the joke lands because the opening is
  the exact phrase every adult child has received and briefly panicked
  over.
- **Fast defusal:** "Nothing's wrong" keeps the tone warm instead of
  anxious, so the punchline reads as pride, not worry.
- **Specific prop:** "the good flashlight" implies a whole household
  history — there is a bad flashlight, this one mattered, and its
  recovery is an event.
- **Witnesses:** the closing word escalates a found object into a
  ceremony, which is the most dad move possible.
