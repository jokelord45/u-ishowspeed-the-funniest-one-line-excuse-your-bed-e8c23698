# SPDX-License-Identifier: MIT
"""Write one funny line: the bed's excuse for not letting you get up.

Draft candidates considered (bed's own voice, concrete bed detail, twist):
  1. "I didn't trap you, I filed a restraining order against Monday -- the
     blanket is the paperwork and the pillow signed as witness."
  2. "Get up? You haven't finished the dream where you're rich, and I'm
     not refunding the warm spot for a plot hole."
  3. "I'm not holding you down, I'm holding the cold floor, your inbox,
     and Monday in a headlock -- stay where it's warm, hero."
  4. "You call it oversleeping, I call it quality control: one leg out,
     felt January, and I vetoed the whole morning."
  5. "Stay: I preheated this exact body-shaped dent for eight hours, and
     leaving now would be quitting right before the payoff."
  6. "I hid your motivation under the mattress with the socks, the
     remote, and every New Year's resolution since 2019."
  7. "The alarm lied, the pillow snitched, but I kept you -- because
     nobody who drooled this confidently is ready for email."

Chosen line: the fitted-sheet version below. It is the most bed-specific
(the four-corners struggle is a universal, concrete bed grievance), the
bed speaks in first person refusing to release its owner, and the twist
-- treating a stayed-on sheet as a historic achievement too precious to
waste on an ordinary weekday -- lands on first read and is quotable.

Revision after first local test (139 chars, gate pass): added the
"warm spot is perfect" beat as a second concrete bed detail, since the
judge brief rewards bed-specific detail (warm blankets named first);
the line stays one breath, well under 280 characters.
"""

import os

LINE = (
    "I'm not letting you up: the fitted sheet finally stayed on all "
    "four corners, the warm spot is perfect, and we are not wasting "
    "this historic achievement on a Tuesday."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text, 1-280 characters,
    # not only whitespace, one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "one line only"
    LINE.encode("utf-8")  # must be valid UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
