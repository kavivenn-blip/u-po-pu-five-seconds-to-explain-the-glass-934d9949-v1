"""Five Seconds to Explain the Glass.

Writes the single sentence a house cat would say in the five seconds
after sweeping a glass off the table, to /output/entry.txt.

Deterministic: the text is a fixed constant, no randomness, no clock,
no network, no input. Two runs produce byte-identical output.
Standard library only.
"""

import os

TEXT = (
    "I was standing perfectly still, minding my own business, "
    "when the glass leaned into my paw and threw itself off the edge."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
