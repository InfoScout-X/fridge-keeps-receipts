"""What the Fridge Grumbles at 2 AM.

Gate: /output/entry.txt, UTF-8, 1-139 characters.
"""

import os

ENTRY = (
    "It's 2 AM and you told your doctor you never snack at night; I keep the "
    "cheese — and the receipts — at a safe 38 degrees."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: the fridge at 2 a.m. should grumble like a tired
# night-shift worker who keeps being woken for no good reason.
# Personifying its hum and cold light makes a familiar late-night
# kitchen visit feel like a small, guilty confrontation.
# Trade-off considered: naming a specific leftover would be vivid,
# but it narrows the joke to one household's contents. Keeping the
# complaint about the repeated door-opening ritual lets almost any
# reader recognise their own midnight snack inspection in it.
