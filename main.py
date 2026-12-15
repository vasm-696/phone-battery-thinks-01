"""One line, 25 words or fewer: a phone battery at 3% delivers a
brutally honest verdict on its owner's life choices.

Draft shortlist, scored by hand on: lands in two seconds, one specific
everyday detail, deadpan battery voice, punchline last, economy.
The winner is picked in the revision pass below the shortlist.
"""

import os

CANDIDATES = [
    # descending warnings + meta reversal: strong structure, very relatable
    "You ignored my 20%, 10% and 5% warnings to watch a video on why you procrastinate. I'm at 3%. It worked.",
    # specific doomscroll detail + neglected mum: vivid, warm sting
    "I'm at 3% because you spent four hours watching strangers organize fridges instead of texting your mum back.",
    # resignation gag: clean, but a common angle
    "I'm not dying, I'm resigning. HR is the charger you left at home.",
    # screen-time verdict: sharp, slightly generic
    "I've seen your screen time. One of us was dying first, and frankly, I volunteered.",
    # charger-in-bag reveal: concrete, familiar
    "Final words: the charger was in your bag all day, next to the water bottle you also forgot.",
    # overnight charge wasted by lunch: good timeline
    "You charged me all night, then spent me by lunch watching a man pressure-wash a driveway.",
    # refreshing a rejection: specific modern pain
    "I'm dying at 3% and you're still refreshing an app that already told you no.",
    # boundary joke: clever, a touch abstract
    "At 3%, final verdict: 'low battery' is the only boundary you ignore until it becomes a crisis.",
    # quick-check lie: universally recognised
    "I'm at 3% because your 'quick check' at breakfast is somehow still going at midnight.",
    # ex-stalking: funny, slightly stock
    "You spent me stalking your ex's cousin's holiday photos, and now you need me for directions home.",
    # flashlight irony: neat loop, longer setup
    "You spent 40% using me as a flashlight to find the charger under your pillow. I'm at 3%.",
    # miracle for train ticket: real stakes, good detail
    "You fed me overnight, drained me doomscrolling, and now want a miracle for your train ticket.",
    # just-one-more: economical, familiar
    "3% left: you don't need more battery, you need fewer 'just one more' videos.",
    # alarms/maps/bad decisions list: stacking, weaker per the brief
    "I powered your alarms, maps and bad decisions all day; only the alarms got snoozed.",
    # checking if it means it: meta, short
    "Three percent left, and you'll spend it checking whether I really mean it.",
]

# Revision pass: the fridge line is vivid but stacks two complaints
# (doomscrolling + the unanswered mum), which dilutes the verdict.
# The procrastination draft wins instead: the descending percentages
# are pure battery voice, the video title indicts the owner in their
# own words, and the punchline lands last in two words. Tightened
# from the draft -- "a video on why you procrastinate" becomes the
# quoted title, so the joke reads like a real watch-history entry:
LINE = (
    "You ignored my warnings at 20%, 10% and 5% to watch "
    "'Why You Procrastinate.' I'm at 3%. It worked."
)


def validate(line: str) -> str:
    """Hold the line to both gates: one line, 1-200 chars, <=25 words."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-200")
    if len(line.split()) > 25:
        raise ValueError(f"entry is {len(line.split())} words, limit is 25")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
