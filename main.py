"""The Funniest Excuse You Overslept With - make.fun entry.

Writes one oversleeping excuse (gate: 1-120 characters, one line)
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Tournament winner of 16 candidates, judged against the winner
patterns in lessons.md / code-lessons.md: one concrete scene
(toddler, toy oven, plastic chicken), two exact timestamps,
and a sharp final turn in the last clause. Field angles avoided:
alarm union/custody battle, cat on phone, blanket hostage,
dream shift/extension, snooze hostage - all crowded in the
visible titles of this 5,938-entry field.
"""

import os
import re

TEXT = (
    "My toddler hid my phone in her toy oven at 6:12, so my 6:30 "
    "alarm roasted inside a plastic chicken until 8:30."
)

MAX_CHARS = 120
_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d gate"
            % (len(text), MAX_CHARS)
        )
    for ch in text:
        if ord(ch) in _FORBIDDEN:
            raise ValueError(
                "entry text holds forbidden character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no extra lines")
    if len(re.findall(r"\b\d{1,2}:\d{2}\b", text)) < 2:
        raise ValueError("excuse must carry two exact timestamps")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_path = (
        os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
