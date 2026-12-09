"""The Funniest Thing Your Phone Would Say.

Writes one line in the phone's own voice -- 100 characters --
to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one line, UTF-8,
no trailing newline, so the file holds 100 characters (1-200 required).

Joke in one line: the phone has watched its owner type "I'm 5 minutes
away" from the couch for three years. The phone is the one witness to
the lie -- and it is done pretending not to notice.
"""

import os

LINE = "I've watched you type 'I'm 5 minutes away' from your couch for three years. We both know you're not."

# Gate is 1-200 chars; fail loudly instead of submitting a too-long line.
assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 1-200"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
