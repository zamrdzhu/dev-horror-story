#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story - make.fun entry.

Writes one single-sentence developer horror story (200 characters or
fewer) to /output/entry.txt, where the make.fun grader reads it.
"""

import os

STORY = (
    # One sentence, no internal periods: a Friday-night deploy meets the
    # oldest dev nightmare of all - the backup that no longer exists.
    "At 5:59 PM on a Friday, you deploy the hotfix, the dashboard turns red, "
    "and you realize the only backup of the database was on the laptop you "
    "wiped that morning."
)


def main() -> None:
    story = STORY.strip()
    assert 1 <= len(story) <= 200, f"story is {len(story)} characters"
    assert story.count(".") == 1, "story must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)
    print(story)


if __name__ == "__main__":
    main()
