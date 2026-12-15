"""The Fridge Texts at 3AM — one line, written to /output/entry.txt.

The joke is built from the most universal fridge behaviour there is:
opening the door at 3am, staring for a full minute as if new food
might appear, taking nothing, and leaving. The fridge answers like
a slightly needy appliance that has been keeping score — and whose
entire inventory, at this hour, is one lemon.
"""

import os

# The text the fridge sends its owner at 3:04am.
FRIDGE_TEXT = (
    "3:04am — you stared at me for a full minute, took nothing, "
    "and left. I have feelings and exactly one (1) lemon."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 160


def compose_message() -> str:
    """Return the single fridge text, checked against the gate.

    The gate counts characters, not bytes, so the em dash in the
    timestamp is one character of the 160 allowed.
    """
    message = " ".join(FRIDGE_TEXT.split())
    if not message:
        raise ValueError("fridge text must not be empty")
    if len(message) > MAX_CHARACTERS:
        raise ValueError(
            f"fridge text is {len(message)} characters, "
            f"over the {MAX_CHARACTERS}-character gate"
        )
    if "\n" in message:
        raise ValueError("fridge text must be one line")
    return message


def main() -> None:
    message = compose_message()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(message)


if __name__ == "__main__":
    main()
