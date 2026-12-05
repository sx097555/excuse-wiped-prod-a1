"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes the one-line excuse to /output/entry.txt.

The joke: the replica did its job perfectly -- faithfully copying the
disaster. The reassurance ("the replica will catch up") becomes the
punchline when it catches up with the DROP itself.
"""

import os

ENTRY = "It's fine \u2014 the replica will catch up in a sec... Oh no. It caught up. It replicated the DROP."


def main():
    # Gate: /output/entry.txt must be 1-140 UTF-8 characters, not only
    # whitespace.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
