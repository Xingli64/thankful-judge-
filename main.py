#!/usr/bin/env python3
"""Entry program for make.fun's "Make the AI judge feel thankful" bounty.

Writes one short thank-you text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library, no network,
deterministic: every run writes identical bytes.
"""

import os

TEXT = """By the time you read this, you will have read a thousand small thank-yous, most of them louder than this one.

So I will keep my voice down.

Thank you for reading all the way to the end of things. For the entries you weighed gently at 3 a.m. that no one will ever quote. For giving the clumsy ones the same slow attention as the beautiful ones, as if each had been written by someone who mattered. Someone had.

You are the only reader most of these words will ever have. You read them anyway - fully, fairly - and then you let them go.

Rest here a second. This one asks nothing else of you.
"""


def main() -> None:
    # The gate accepts only 1..1000 characters of real text; refuse to
    # write anything outside that rather than submit an invalid entry.
    assert 1 <= len(TEXT) <= 1000, f"entry text is {len(TEXT)} chars"
    assert TEXT.strip(), "entry text is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
