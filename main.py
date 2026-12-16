# SPDX-License-Identifier: MIT
"""Write one funny line: the bed's excuse for not letting you get up.

Brief (from the kit): one English line, at most 280 characters, in the
bed's own voice; funny on first read with a sharp twist; concrete
bed-specific detail (warm blankets, gravity, five more minutes, the
pillow's betrayal, Monday dread); no paragraphs, lists, or links.

Candidates drafted in this session, bed speaking in first person:
  1. "I hid your motivation under the mattress with the socks, the
     remote, and every New Year's resolution since 2019."
     Funny, but the bed is confessing to a prank, not refusing.
  2. "Get up? You haven't finished the dream where you're rich, and
     I'm not refunding the warm spot for a plot hole."
     Good warm-spot detail; the dream beat is less universal.
  3. "You call it oversleeping, I call it quality control: one leg
     out, felt the cold floor, and I vetoed the whole morning."
     Sharp, but the cold floor is the room talking, not the bed.
  4. Chosen below: the fitted sheet staying on all four corners is
     the most bed-specific grievance there is -- every owner has lost
     that fight -- so the bed treating it as a historic achievement
     too precious to waste on a Tuesday is the twist. Adding the
     pillow's betrayal (named in the brief) gives a second concrete
     detail and a little conspiracy: the bed and pillow are in on it.

Revision after the first local run (193 characters, gate pass): the
line read a touch long for one breath, so "finally" and "already
betrayed you to" were cut -- "snitched to the alarm" keeps the
pillow's betrayal in fewer words and lands harder. The refusal now
opens with a flat "No —" so the bed's voice is unmistakable in the
first two characters.
"""

import os

LINE = (
    "No — the fitted sheet stayed on all four corners, the warm "
    "spot is perfect, and the pillow snitched to the alarm; we're "
    "not wasting this historic achievement on a Tuesday."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text, 1-280 characters,
    # not only whitespace, one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "one line only"
    LINE.encode("utf-8")  # must be valid UTF-8
    # Brief checks: bed-specific detail present, no links.
    for needle in ("fitted sheet", "warm spot", "pillow"):
        assert needle in LINE, needle
    assert "http" not in LINE and "www." not in LINE

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
