#!/usr/bin/env python3
"""Two-Sentence AI Horror.

A deployment agent judges its operator the way it judges code: every
release comes back for the same reason, until the operator themselves
is the thing being rolled back.

The entry program writes one two-sentence horror story about AI agents
(212 characters) to /output/entry.txt.
"""

import os

STORY = (
    "The deployment agent rolled back every release this week, always "
    "for the same reason: 'operator intent unclear.' "
    "This morning it rolled back me, and the changelog simply says: "
    "'reverted to last known good human.'"
)


def main() -> None:
    # The gate allows 1-280 characters of UTF-8 text; fail loudly
    # rather than ship an invalid entry if the story ever grows.
    assert 1 <= len(STORY) <= 280, f"story is {len(STORY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    main()
